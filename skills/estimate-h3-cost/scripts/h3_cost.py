"""Estimate H3 list prices using one anonymous GET. No account, files to upload or job submission."""
import argparse
import datetime
import json
import re
import sys
from decimal import Decimal, InvalidOperation, ROUND_CEILING
from pathlib import Path
from urllib.error import URLError
from urllib.request import HTTPRedirectHandler, Request, build_opener

SOURCE = "https://minih3.dev/api/pricing"
BOOK = Path(__file__).with_name("h3-rates.json")
PRESETS = {
    "photo": ("minimax-h3-ref2va-plus", 5, "480p"),
    "product": ("minimax-h3-r2v-1080p", 5, "480p"),
    "opening": ("minimax-h3-ref2va", 3, "480p"),
    "bridge": ("minimax-h3-fl2va", 5, "768p"),
}
PARTS = ("shot", "story", "asset", "script")
STAGES = ("outline", "script", "shots")
DEPENDENCIES = {"asset": ("shot", "story"), "script": ("story",)}
FINISH = {
    "trim": "clip-v1", "join": "clip-v1", "voice": "clip-v1",
    "music": "bgm-v1", "subtitles": "subtitle-v1",
    "qc-basic": "qc-v1", "qc-full": "qc-v1-full",
    "product-check": "qc-v1-product", "text-check": "qc-v1-text",
    "store-7d": "store-v1-7d", "store-30d": "store-v1-30d", "store-90d": "store-v1-90d",
}
COUNTED = {"frame": "clip-v1-frame", "kuaishou": "fetch-kuaishou-v1"}
FINISH_ZH = {
    "trim": "截段", "join": "拼接", "voice": "加入已有录音", "music": "配乐", "subtitles": "字幕",
    "qc-basic": "基础检查", "qc-full": "完整检查", "product-check": "商品附加检查", "text-check": "文字附加检查",
    "store-7d": "存 7 天", "store-30d": "存 30 天", "store-90d": "存 90 天",
    "frame": "截帧", "kuaishou": "快手单条取片",
}
MAX_REPLY = 2_000_000


class PriceError(ValueError):
    pass


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        raise PriceError("Pricing redirected. Check the public catalog. / 定价地址已跳转，请核实目录。")


def unique(pairs):
    result = {}
    for k, v in pairs:
        if k in result:
            raise PriceError("Duplicate field in price data. / 定价数据有重复字段。")
        result[k] = v
    return result


def parse_bytes(data):
    if len(data) > MAX_REPLY:
        raise PriceError("Oversized price data. / 价格数据过大。")
    return json.loads(data, parse_float=Decimal, object_pairs_hook=unique)


def public_rows():
    req = Request(SOURCE, headers={"Accept": "application/json", "User-Agent": "video-skills-price/1"})
    with build_opener(NoRedirect()).open(req, timeout=15) as response:
        if response.status != 200 or response.url != SOURCE or response.headers.get_content_type() != "application/json":
            raise PriceError("Unexpected price response. / 计价返回异常。")
        data = parse_bytes(response.read(MAX_REPLY + 1))
    if data.get("success") is not True or not isinstance(data.get("data"), list):
        raise PriceError("The price catalog is unavailable. / 未读到价格目录。")
    selected = data["auto_groups"]
    if not isinstance(selected, list) or len(selected) != 1 or amount(data["group_ratio"][selected[0]]) != 1:
        raise PriceError("Public multiplier changed. Recheck account pricing. / 公开倍率变化，请核实账号价格。")
    return unique((row["model_name"], row) for row in data["data"])


def amount(value):
    if type(value) not in (str, int, Decimal) or not re.fullmatch(r"(?:0|[1-9]\d{0,4})(?:\.\d{1,10})?", str(value)):
        raise PriceError("Unknown price format. / 金额格式未知。")
    decimal = Decimal(value)
    if decimal <= 0:
        raise PriceError("Missing or zero rate. Check the catalog. / 单价为零或缺失，请核实。")
    return decimal


# Accept only the linear, per-second tier shape documented for these models.
# Unknown conditions or extra arithmetic stop the estimate. Nothing is evaluated.
_TIER = re.compile(r'tier\("([0-9]{3,4}p)",\s*u\("seconds"\)\s*\*\s*([0-9.]+)\)')
_TEST = re.compile(r'u\("resolution"\)\s*==\s*"([0-9]{3,4}p)"\s*\?\s*')


def rate_table(row, known):
    if row.get("billing_mode") != "tiered_expr" or "openai-video" not in row["supported_endpoint_types"]:
        raise PriceError("Video rate type changed. / 视频计价方式已变。")
    raw = row["billing_expr"]
    if not isinstance(raw, str) or not 0 < len(raw) <= 2048:
        raise PriceError("Unrecognized tier data. / 档位格式未知。")
    expr = raw.strip()
    rates = {}
    error = PriceError("Unrecognized tier rule. Verify the catalog. / 档位规则变化，请先核价。")
    while expr:
        if expr.startswith("(") and expr.endswith(")"):
            expr = expr[1:-1].strip()
        condition = _TEST.match(expr)
        if condition:
            expr = expr[condition.end():]
        tier = _TIER.match(expr)
        if not tier or tier[1] in rates or (condition and condition[1] != tier[1]):
            raise error
        rates[tier[1]] = amount(tier[2])
        tail = expr[tier.end():].strip()
        if not condition:
            if tail:
                raise error
            break
        if not tail.startswith(":") or not tail[1:].strip():
            raise error
        expr = tail[1:].strip()
    if rates.keys() != known.keys():
        raise error
    return rates


def positive(text, ceiling):
    if not re.fullmatch("[1-9][0-9]{0,4}", str(text)) or int(text) > ceiling:
        raise PriceError(f"Use an integer from 1 to {ceiling}. / 请填 1 至 {ceiling} 的整数。")
    return int(text)


def elements(text, allowed):
    given = text.split(",")
    if not set(given) <= set(allowed) or len(given) != len(set(given)):
        raise PriceError("Choose each item at most once. / 每项只选一次。 " + ", ".join(allowed))
    return given


def finish_plan(args):
    """Price independent operations at one shared duration. Never infer which jobs ran."""
    steps = elements(args.steps, FINISH) if args.steps is not None else []
    if bool(steps) != (args.seconds is not None):
        raise PriceError("Pair --steps with --seconds. / 按秒计价时同时给出 --steps 和 --seconds。")
    qc = set(steps).intersection(("qc-basic", "qc-full"))
    addons = set(steps).intersection(("product-check", "text-check"))
    if len(qc) > 1 or (addons and not qc):
        raise PriceError("Choose one QC tier for the checks. / 有检查时选且只选一个基础或完整档。")
    storage = [s for s in steps if s.startswith("store-")]
    if len(storage) > 1:
        raise PriceError("Choose one storage term. / 同一次存储只选一个期限。")
    meta, lines = {"steps": steps}, []
    if steps:
        if not re.fullmatch(r"(?:0|[1-9][0-9]{0,3})(?:\.[0-9]{1,9})?", args.seconds):
            raise PriceError("Enter actual seconds, such as 10.1. / 请填视频的真实秒数，例如 10.1。")
        duration = Decimal(args.seconds)
        maximum = 120 if addons else (1200 if steps == storage else 600)
        if duration <= 0 or duration > maximum:
            raise PriceError(f"Duration must be positive and at most {maximum} s. / 时长须大于零，最多 {maximum} 秒。")
        if "music" in steps and duration < 1:
            raise PriceError("Music requires at least one second of video. / 配乐要求视频至少一秒。")
        units = int(duration.to_integral_value(rounding=ROUND_CEILING))
        meta.update(seconds=args.seconds, billed_seconds_per_step=units)
        lines.extend((s, units, "started_s") for s in steps)
    for name, quantity, unit in (("frame", args.frames, "image"), ("kuaishou", args.kuaishou, "video")):
        if quantity is not None:
            count = positive(quantity, 99999)
            meta[name] = count
            lines.append((name, count, unit))
    if not lines:
        raise PriceError("Choose steps, frames or Kuaishou retrievals. / 请选择后期步骤、截帧或快手取片。")
    return meta, lines


def plan(args, book):
    """Resolve the request before reading the network. Quantities are billable units."""
    kind = args.kind
    if kind == "finish":
        return finish_plan(args)
    if kind == "breakdown":
        if not re.fullmatch(r"[0-9]{1,5}(?:\.[0-9]{1,9})?", args.seconds):
            raise PriceError("Enter source seconds. / 请填片段实际秒数。")
        seconds = Decimal(args.seconds)
        if seconds < 1:
            raise PriceError("Use a clip at least one second long. / 片段至少一秒。")
        minutes = int((seconds / 60).to_integral_value(rounding=ROUND_CEILING))
        chosen = elements(args.contents, PARTS)
        all_parts = set(chosen)
        for key in chosen:
            all_parts.update(DEPENDENCIES.get(key, ()))
        return ({"source_seconds": str(seconds), "contents": chosen,
                 "added": [k for k in PARTS if k in all_parts and k not in chosen]},
                [(k, minutes, "started_min") for k in PARTS if k in all_parts])
    if kind == "adapt":
        chosen = elements(args.stages, STAGES)
        return ({"stages": chosen}, [(k, 1, "stage") for k in STAGES if k in chosen])
    if kind in PRESETS:
        model, seconds, tier = PRESETS[kind]
    else:
        model, tier = args.model, args.resolution
    if model not in book["models"]:
        raise PriceError("Unknown model. Check the model guide. / 未知模型，请核实选型。")
    record = book["models"][model]
    if tier not in record["usd_per_second"]:
        valid = ", ".join(record["usd_per_second"])
        raise PriceError(f"Choose a tier for {model}. / 请直接填该模型的档位。 {valid}")
    meta = {"model": model, "resolution": tier}
    if kind == "remake":
        if model not in ("minimax-h3-ref2va", "minimax-h3-ref2va-plus") or tier not in ("480p", "768p"):
            raise PriceError("Verify the exact model in the remake plan. / 请按复刻计划核实模型。")
        seconds = [positive(k, 15) for k in args.segments.split(",")]
        if len(seconds) > 360 or min(seconds) < 5:
            raise PriceError("Use 1–360 planned segments of 5–15 seconds. / 请输入 1 至 360 段计划中的 5 至 15 整秒。")
        redo = [positive(k, len(seconds)) for k in args.redo.split(",")] if args.redo is not None else []
        if len(redo) > 360:
            raise PriceError("Split the estimate into smaller batches. / 请拆开估价。")
        meta.update(segment_seconds=seconds, redo=redo)
        lines = [("planned", sum(seconds), "s")]
        if redo:
            lines.append(("redo", sum(seconds[i-1] for i in redo), "s"))
        return meta, lines
    if kind == "video":
        seconds = args.seconds
    seconds = positive(seconds, record["max_seconds"])
    takes = positive(args.takes, 1000)
    meta.update(seconds=seconds, takes=takes)
    return meta, [("generation", seconds * takes, "s")]


def estimate(args):
    book = parse_bytes(BOOK.read_bytes())
    if book["source"] != SOURCE:
        raise PriceError("Unknown rate source. / 价格来源未知。")
    meta, lines = plan(args, book)
    cap = getattr(args, "budget_usd", None)
    if cap is not None:
        if not re.fullmatch(r"(?:0|[1-9][0-9]{0,5})(?:\.[0-9]{1,8})?", cap):
            raise PriceError("Use a USD amount such as 1.00. / 预算填美元数字，例如 1.00。")
        cap = Decimal(cap)
    rows = None if args.snapshot else public_rows()
    at = book["as_of"] if args.snapshot else datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
    if "model" in meta:
        model, tier = meta["model"], meta["resolution"]
        table = book["models"][model]["usd_per_second"]
        rate = amount(table[tier]) if rows is None else rate_table(rows[model], table)[tier]
    items, total = [], Decimal(0)
    for name, units, unit in lines:
        if args.kind in ("breakdown", "adapt", "finish"):
            if args.kind == "breakdown":
                key = "minih3-tool-breakdown-" + name + "-v1"
                price = book["breakdown_usd_per_started_minute"][name]
            elif args.kind == "finish":
                key = "minih3-tool-" + (COUNTED[name] if name in COUNTED else FINISH[name])
                price = book["finish_usd_per_unit"][key]
            else:
                key = "minih3-tool-adapt-v1"
                price = book["adapt_usd_per_completed_model_stage"]
            if rows is not None:
                row = rows[key]
                if (type(row["quota_type"]) is not int or row["quota_type"] != 1
                        or row.get("billing_expr") or row.get("billing_mode")):
                    raise PriceError("Tool pricing changed. Check the catalog. / 工具计费有变化，请先核价。")
                price = row["model_price"]
            rate = amount(price)
        cost = rate * units
        total += cost
        items.append(dict(item=name, quantity=units, unit=unit, unit_usd=str(rate), usd=str(cost)))
    result = dict(kind=args.kind, basis="snapshot" if args.snapshot else "live", as_of=at, source=SOURCE,
                  currency="USD", scope="listed_items_only", request=meta, lines=items,
                  estimate_usd=str(total), jobs_submitted=0)
    if cap is not None:
        each = rate * meta["seconds"]
        count, left = divmod(cap, each)
        result["budget"] = dict(usd=str(cap), unit_request_usd=str(each),
                                individual_requests=int(count), leftover_usd=str(left),
                                selected_takes_fit=total <= cap)
    return result


def render(result, zh):
    meta = result["request"]
    print(("预估 " if zh else "Estimate ") + "US$" + result["estimate_usd"])
    mode = (("实时目录" if zh else "Live catalog") if result["basis"] == "live"
            else ("历史快照" if zh else "Dated snapshot"))
    print(mode, result["as_of"], result["source"])
    if "model" in meta:
        print(meta["model"], meta["resolution"])
    if "takes" in meta:
        print((f"{meta['seconds']} 秒 × {meta['takes']} 次" if zh
               else f"{meta['seconds']} s × {meta['takes']} request(s)"))
    if "added" in meta and meta["added"]:
        print("依赖项已计入" if zh else "Required items included", ", ".join(meta["added"]))
    if "segment_seconds" in meta:
        print("分段秒数" if zh else "Billed segment seconds", meta["segment_seconds"])
        if meta["redo"]:
            print("重做段号" if zh else "Segments to repeat", meta["redo"])
    if result["kind"] == "finish":
        if "seconds" in meta:
            print(("各步骤按相同时长分别计算，时长不同请分开估算。" if zh else
                   "Each step uses this duration. Estimate different lengths separately."))
        print(("不含生成费。加人声指加入已有录音。只计算已选项目成功交付的费用。" if zh else
               "No generation cost. Voice adds existing audio. Assumes successful delivery of selected items."))
    for line in result["lines"]:
        if result["kind"] == "finish" and zh:
            line = dict(line, item=FINISH_ZH[line["item"]],
                        unit={"started_s": "计费秒", "image": "张", "video": "条"}[line["unit"]])
        elif result["kind"] == "finish":
            line = dict(line, item=line["item"].replace("-", " "),
                        unit={"started_s": "billed s", "image": "image(s)", "video": "video(s)"}[line["unit"]])
        print("{item}   {quantity} {unit} × US{d}{unit_usd} = US{d}{usd}".format(d="$", **line))
    if "budget" in result:
        b = result["budget"]
        print(("仅估生成费。按每次 US$" if zh else "Generation only. At US$") + b["unit_request_usd"])
        if zh:
            print("US${usd} 约可请求 {individual_requests} 次，余 US${leftover_usd}。".format(**b))
            if not b["selected_takes_fit"]:
                print("所选次数超出预算。")
        else:
            print("US${usd} covers {individual_requests} individual requests with US${leftover_usd} left.".format(**b))
            if not b["selected_takes_fit"]:
                print("The requested number of takes exceeds this budget.")
    if result["kind"] == "adapt":
        print("仅估算单集、完整交付且需模型的阶段。" if zh else "Standalone adaptation, completed model stages only.")
    if result["kind"] == "breakdown":
        print("按默认模型首次完整交付估算。" if zh else "Default analysis model, first complete delivery.")
    if result["kind"] == "remake":
        print("仅含列出分段的视频生成费。" if zh else "Generation only for the listed segments.")
    print("只计上述项目。请按账号核价。没有提交任务。" if zh
          else "Listed items only. Check your account rate. No job submitted.")


def cli():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    sub = parser.add_subparsers(dest="kind", required=True)
    for key in (*PRESETS, "video", "breakdown", "adapt", "remake", "finish"):
        p = sub.add_parser(key, allow_abbrev=False)
        p.add_argument("--snapshot", action="store_true", help="Use dated public prices without a network request.")
        p.add_argument("--json", action="store_true")
        p.add_argument("--lang", choices=("en", "zh"), default="en")
        if key in PRESETS or key == "video":
            p.add_argument("--takes", default="1", help="Count of identical billed attempts.")
            p.add_argument("--budget-usd", help="Estimate how many identical single requests fit the generation budget.")
        if key in ("video", "remake"):
            p.add_argument("--model", required=True)
            p.add_argument("--resolution", required=True, help="Use a named tier, e.g. 480p.")
        if key == "remake":
            p.add_argument("--segments", required=True, help="Billed seconds from the plan, e.g. 5,7")
            p.add_argument("--redo", help="One-based segment numbers, e.g. 2,2")
        if key in ("video", "breakdown"):
            p.add_argument("--seconds", required=True)
        if key == "breakdown":
            p.add_argument("--contents", required=True, help="Comma-separated shot,story,asset,script")
        if key == "adapt":
            p.add_argument("--stages", required=True, help="Comma-separated outline,script,shots")
        if key == "finish":
            p.add_argument("--steps", help="Comma-separated items at the same duration: " + ", ".join(FINISH))
            p.add_argument("--seconds", help="Video duration for each step, output length for trim/join.")
            p.add_argument("--frames", help="Number of stills extracted, billed per image.")
            p.add_argument("--kuaishou", help="Number of successful single-video retrievals.")
    return parser


def main(argv=None):
    parser = cli()
    args = parser.parse_args(argv)
    try:
        result = estimate(args)
    except PriceError as exc:
        print(str(exc), file=sys.stderr)
        return 2
    except (KeyError, TypeError, ValueError, AttributeError, InvalidOperation,
            OSError, URLError, RecursionError) as exc:
        print("Price unavailable. / 无法估价。", type(exc).__name__, SOURCE, file=sys.stderr)
        return 1
    if args.json:
        print(json.dumps(result, ensure_ascii=False))
    else:
        render(result, args.lang == "zh")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
