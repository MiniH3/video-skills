# Find a hook to try with your own footage

[中文](find-a-video.zh-CN.md) · [Get a MiniH3 key](../START.md#account) · [Connect your agent](../START.md#agent) · [Updates](updates.md)

**[See what's trending on MiniH3](https://minih3.dev/?utm_source=github&utm_medium=readme&utm_campaign=video-skills&utm_content=trending)**

On the home page, find the TikTok recommendations and choose a category. Open a video and note the second that caught your attention. If you can adapt it, copy its original link and [hand it to your agent](#link). Already saved a clip? Skip straight to that step.

[Find a clip](#find) · [Markets](#country) · [More charts](#more) · [Products](#shop) · [Drama](#drama) · [Costs](#price)

<a name="find"></a>

## I know what I sell. Where do I start?

Replace “backpack” with your product and give this to an agent that can call MiniH3. For fiction, [use the drama request](#drama).

```text
Check the free daily
product ad list on MiniH3. I
sell a commuter backpack and
want to show how much it
holds. Give me up to five
titles, original links, any
durations and the list update
time. Which title would you
check first? Flag anything you
can't tell from a title. Wait
for me to pick one. No
downloads, uploads or paid
calls.
https://minih3.dev/api-docs/en/tool_trending/md
```

**What to expect.** The daily list draws on TikTok. Pick product ads, short dramas, talking heads, interviews or explainers. Your agent uses your product to shortlist titles. The API filters by category. It has no keyword search or view ranking for this list. Try another category or bring a link if none fit.

**Try the free API.** Allow `minih3-tool-trending` on a limited key, [set `MINIH3_API_KEY` privately](../START.md#key) and run this in a macOS or Linux shell. The call lists references and works with a zero balance. Keep your key on your machine.

```bash
curl -q -sS --max-time 60 \
  'https://api.minih3.dev/v1/tools/trending' \
  -H 'Content-Type: application/json' \
  --data '{"category":"product_ad","limit":5}' \
  -H @- <<AUTH
Authorization: Bearer ${MINIH3_API_KEY:?Set MINIH3_API_KEY}
AUTH
```

Pick a video's `url` from `items`. The list was read at `updated_at`. For short drama, change `product_ad` to `short_drama`. For another page, repeat the filters with `next_cursor` as `cursor`. If you see 403 `permission_denied`, check which key your project loaded and its permissions, or [browse manually](https://minih3.dev/?utm_source=github&utm_medium=readme&utm_campaign=video-skills&utm_content=trending).

<a name="country"></a>

## What are people watching in my market?

Replace the whole JSON value after `--data` with one row below. Keep the shell quotes. Run country and category queries separately.

| What you want | Request body |
| --- | --- |
| Top five on the latest US weekly video chart | `{"country":"US","kind":"videos","limit":5}` |
| Trending hashtags in the Philippines over seven days | `{"country":"PH","kind":"hashtags","limit":5}` |

- **Weekly videos** cover the US, Indonesia, Thailand and Vietnam. They rank by views, excluding paid promotion. Look for `week_end`. Charts usually trail by about a week. Durations are blank, so confirm length before pricing the breakdown.
- **Hashtags** also cover the Philippines, Malaysia and Singapore. Post and view counts belong to the tag. Example videos can come from anywhere and may be absent. Follow the tag to choose an individual video. Only a video link works for retrieval.
- Check `available`, `notes` and dates. A previous list can stay up for 14 days. Leave gaps visible. On 400 check the country, category and list type. On 503 wait a minute before retrying. [Official fields and limits](https://minih3.dev/api-docs/en/tool_trending/md)

<a name="more"></a>

## More charts and watchlists

**[Browse MiniH3 trends](https://minih3.dev/?utm_source=github&utm_medium=readme&utm_campaign=video-skills&utm_content=trending)** · [Get a free shortlist](#find) · [Use your link](#link)

These charts live on the publishers' sites. Pick a move or a story beat you can describe in a sentence. Each list measures something different. Compare videos within one list.

**Products and ads**

- [Douyin hot topics](https://www.douyin.com/share/billboard) shows what people are discussing. Look for a relevant demonstration on Douyin. A topic score tells you little about views for one video. With permission, [bring the individual clip](#link).
- [Bilibili rankings](https://www.bilibili.com/v/popular/rank) group videos by topic. Try a tech review and mark the first second you see the product working. Several signals contribute to rank.
- [TikTok Top Ads](https://ads.tiktok.com/business/creativecenter/inspiration/topads/pc/en) lets you browse by region, industry and advertising objective. Does the ad open with the product or its result? Keep these ads separate from [weekly videos on MiniH3](#country).

**Short dramas**

- Hongguo ranks by a mix of viewing and engagement. Browse [all dramas](https://hongguoduanju.com/rank/hot-drama), [live action](https://hongguoduanju.com/rank/hot-real-drama), [motion comics](https://hongguoduanju.com/rank/hot-comic-drama) or [AI drama](https://hongguoduanju.com/rank/hot-ai-drama). Take two stories with a similar premise. When does the audience learn the secret?
- [DramaBox Trending](https://www.dramabox.com/more/trending) gives you short drama premises. Describe the conflict in one line and [plan a scene](#drama) with your own cast and ending.

**Our YouTube picks** · [Mini bags](../research/openings.md#bag) · [Packing](../research/openings.md#case) · [Markers](../research/openings.md#color) · [Iced coffee](../research/openings.md#drink) · [Jewelry](../research/openings.md#ring). We sampled [84 Shorts](../research/openings.md) on Dec 27, 2026. One mini bag video showed a small item first and handed over the bag at 14.82s. We tried [pausing at the opening before putting the item inside](shot-ideas.md#zip-in).

**Next step**　Use charts, ad pages and episode pages for research. Some listings depend on location or login. Make your own version from [a photo](product-shot.md), [an authorized video](workflow.md#local) or [a new script](workflow.md#text). See the table below for the links MiniH3 can fetch and the price of each.

<a name="link"></a>

## I already have a reference

If you only have permission to watch, describe the action and start with [your own photo](product-shot.md) or [an original script](workflow.md#text). Before sending a video to MiniH3, confirm you have permission to use and adapt it. Give your agent the link privately.

```text
I can adapt this
video. Check MiniH3's current
rates. Price one retrieval, a
shot list and a full
adaptation separately. List
unknowns and what each service
would receive. Wait for my
approval to fetch one video.
Ask again before the next
step.
https://minih3.dev/api-docs/en/guides/remake-flow/md
```

| Source | Successful fetch in USD and required link |
| --- | --- |
| [TikTok](https://minih3.dev/api-docs/en/tool_fetch_tiktok_v1/md) | **$0.001** · A regular video link. `/shortdrama/episode/` links are unsupported |
| [Douyin](https://minih3.dev/api-docs/en/tool_fetch_douyin_v1/md) | **$0.002** · One shared clip. A zero view count means views are hidden |
| [Kuaishou](https://minih3.dev/api-docs/en/tool_fetch_kuaishou_v1/md) | **$0.002** · One public clip from the Chinese service |
| [Xiaohongshu](https://minih3.dev/api-docs/en/tool_fetch_xhs_v1/md) | **$0.020** · A video note's full share link with its parameters intact |
| [WeChat Channels](https://minih3.dev/api-docs/en/tool_fetch_wechat_channels_v1/md) | **$0.020** · One in-app share link or the ID from a channel listing |

**Want recent posts from a particular WeChat channel?** Give [the listing tool](https://minih3.dev/api-docs/en/tool_wechat_channel_list_v1/md) one video link from that channel. It returns up to 30 posts, newest first, for $0.10 when it finds posts. Fetching a video costs extra. Skip the list if you already have the right link.

**After you choose.** Once approved, send that one link as `url` to the matching API above. Keep the returned `media_url` private. It lasts 24 hours. Pass it as `video_url` to [the breakdown](workflow.md#breakdown) with the actual duration. Have an authorized MP4 or MOV from another source? [Upload the file](workflow.md#local) only after checking what will be sent.

<a name="shop"></a>

## Put my product in the scene

```text
Use MiniH3 for my
version of a product ad. I'll
supply a reference I can adapt
and a product photo. Ask which
variant and what to
demonstrate. Keep the timing.
Replace the branding,
packaging and copy. Quote the
first segment and the full
job. Wait before data calls,
uploads or charges.
https://minih3.dev/api-docs/en/guides/ecommerce-tiktok/md
```

- With your own image, skip paid product lookup. With a link, [read the listing](https://minih3.dev/api-docs/en/tool_product_card_v1/md). With a category, [search for products](https://minih3.dev/api-docs/en/tool_product_search_v1/md). Markets include 1688, Pinduoduo, AliExpress, Temu, Taobao/Tmall, Shopee and JD. [Check market limits and fees per page or card](cost.md#listing).
- Confirm the variant, market, facts and image rights before [changing the product](product-swap.md). For a capacity demo, start with the card holder beside the bag, then show it going in. Keep visual effects separate from performance claims. [See 15 approaches](shot-ideas.md#tide-port)

<a name="drama"></a>

## Rewrite the turn in a short drama

```text
On MiniH3, check the
free short_drama list. Give me
up to five titles, original
links and the list date. I
want a gift scene for two
people. I'll watch one, pick
the turning point and bring my
own cast and props. Wait for
my choice. No downloads,
uploads or paid calls.
https://minih3.dev/api-docs/en/tool_trending/md
```

[Watch five ways to turn a scene](shot-ideas.md#garden-gift). Only have a story? [Start from text](workflow.md#text). With adaptation rights, [break down one episode](remake.md#episode). Check who looks at whom, when things change and what carries into the next shot. [Keep the cast consistent across episodes](remake.md#series).

<a name="price"></a>

## Price the whole job before you shoot

Take a TikTok reference up to one minute long. Use the default breakdown, one adaptation pass and your own images. Shoot three 10-second segments with Plus at 768p. These **cumulative USD estimates** use [public rates checked Dec 27, 2026](https://minih3.dev/api/pricing). Each row includes all earlier steps.

| Stop after | Total |
| --- | ---: |
| Listing references | $0 |
| Fetching one video | $0.001 |
| Receiving all four breakdowns | $0.301 |
| One outline, script and storyboard | $0.361 |
| Shooting the first 10 seconds | **$0.511** |
| Shooting all 30 seconds | **$0.811** |

Only need a shot list? Fetching the video and requesting `shot` alone totals $0.021. That's a separate path. Remake planning is free. Budget separately for product data, new images, voices, editing and retakes. Check your account rate first.

1. Approve retrieval and analysis costs. Check the [breakdown](workflow.md#breakdown), then review the [changes](workflow.md#adapt) and [storyboard](workflow.md#shots).
2. [Attach your plan](first-segment.md#plan). Check images, resolution and price. The code example defaults to 480p. This budget uses 768p. The remake planner requires [approval for all planned H3 segments](first-segment.md#approve), $0.450 here. This step orders nothing. If you only have budget approval for one segment, stop at the quote. Once the full plan is approved, separately confirm $0.150 for the first segment and [submit, track and download that one](first-segment.md#send).
3. Check product details, movement and faces. [Verify the charge](cost.md#check-charge) before continuing. After an interruption, [recover the tool job](workflow.md#recover-tool) or [look up the video](first-segment.md#recover). Never resubmit while acceptance is uncertain.

[20 real takes](../README.md#watch) · [Segment budget](product-swap.md#budget) · [Official remake steps](https://minih3.dev/api-docs/en/guides/remake-flow/md)

<sub>On Dec 28 we used a key with list access and retrieved five links each for product ads and short dramas. Daily results are category samples. Their order does not indicate a view ranking. We stopped at the list. The homepage examples were made separately.</sub>
