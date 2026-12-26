# Choose the right shot · 按素材选

[Examples](https://github.com/MiniH3/video-skills/blob/main/examples/make.md) · [对比价](https://github.com/MiniH3/video-skills/blob/main/guides/price-check.zh-CN.md) · [开通与升级](https://github.com/MiniH3/video-skills/blob/main/START.zh-CN.md)

| Case or earlier link | What the user supplies | What comes back |
| --- | --- | --- |
| paint · shop | One product photo | A full view of the action |
| ocean · ad | Brush or roller | A surreal transformation |
| star · drama | Character and prop together | One take with a delayed reveal |
| glow · creator | Character | A reaction with a requested voice. Verify speech before captioning |
| splash · product | Two product photos, A then B | Two independent shoots and a muted side-by-side cut |
| opening | Product photo and original local ad | One new four-second shot. Use the first three seconds in place of the old opening |
| retake | Reference image and local timeline with a confirmed middle interval | One five-second insert and the revised cut |
| room · tripod | Empty room | A static view with furniture appearing |
| outfit · timing | Adult model, then jacket | 480p and 768p takes and a muted comparison |
| trailer | One model or vehicle | Two seven-second originals and a muted ten-second first cut |
| label · lantern | Photo with a label | Close-up with a hold |
| frame · hook-square | Product photo | Square product view |
| pour | Dessert photo | Landscape food close-up |
| detail | Shoe or product with a fastener | Detail to full silhouette |
| race | Miniature car | Vertical action concept |
| dialogue | Scene with two adults, then right-side actor | One two-person scene with requested dialogue |

These are starting directions. Use each user's actual object. For instance, on a coffee cake replace the berry wording. Pass one `--brief` per requested take, in order. Never claim fixed seeds preserve identity. For the same image twice use a one-photo recipe with multiple takes such as trailer.

```sh
python3 -ISB scripts/case.py quote pour --image "$PHOTO" --run "$RUN" --brief 'Keep the coffee cake in <Picture 1>. A ribbon of icing settles on the crust. Keep the plate still and show the full edge.'
python3 -ISB scripts/case.py quote splash --image "$A" --image "$B" --run "$PAIR"
python3 -ISB scripts/case.py quote outfit --image "$MODEL" --image "$JACKET" --first --run "$TEST"
```

For the two shoes, each take sees one image as `<Picture 1>`. For one take with two images, both go to the official temporary upload API, then their URLs go directly to MiniH3 in order. URLs remain in memory. The person and clothing must be authorized. The portrait must be an adult. Each photo must be a single upright JPEG, PNG or WebP, ≤10 MB, each side 256–5760 px and aspect ratio 0.4–2.5. If an edit or metadata removal is needed, create a separate approved input and quote again.

## Use an existing local cut

Use a copy the user owns or is licensed to edit. For an owned source, set `--rights owned`. Otherwise confirm the license and use `--rights licensed-for-edit`. Match the source shape with `--orientation landscape`, `portrait` or `1:1`. Use an upright constant-frame-rate SDR timeline. The script checks compatibility before spending. Keep the original and confirm new boundaries after any conversion.

```sh
python3 -ISB scripts/case.py quote opening --image "$PHOTO" --original "$CUT" --rights owned --run "$AD"
python3 -ISB scripts/case.py quote retake --image "$PHOTO" --original "$CUT" --rights owned --start 156 --end 228 --run "$INSERT"
```

Frame numbers start at zero. The end is exclusive. Bounds 156–228 belong only to the example at 24 fps. For a different film, inspect the actual frames and get the interval approved. The insert uses the end of the new take, the opening uses its start. The script fits the replacement without cropping. Check for padding, different lighting, continuity and changes to words. If the automatic shot list misses a cut, use the [editable breakdown](https://github.com/MiniH3/video-skills/tree/main/skills/video-breakdown) before quoting. Do not infer timing from a split-screen display. A paid server analysis uses a separate [MiniH3 session](https://github.com/MiniH3/video-skills/tree/main/examples/minih3).

<a name="recover"></a>

## Recover without paying again · 原单恢复

- Use `python3 -ISB scripts/case.py status --run "$RUN"` for a lookup. Use `resume --run "$RUN" --wait 1800` to wait and collect. The same commands work after a lost response. The lookup uses the original account and the saved request key. Leave partial files and the exact directory in place. A download can resume if the server supplies a matching range and identity.
- If a paid run stopped halfway, retrieve the accepted part. An absent receipt, an unresolved lookup or a failed job is a reason to check account usage and [support](https://minih3.dev/support). Never create a fresh run just to retry. If a second shot was never submitted, plan that missing shot separately after reconciling the first. A failed job may be refunded. Confirm the record before reporting a net amount.
- If a downloaded file or local edit needs work, retain the originals. Do not re-order the video. A result from a local edit is a suggested cut. Report any bill discrepancy or unreviewed sound. The [full workflow](https://github.com/MiniH3/video-skills/blob/main/guides/workflow.md) covers deliberate, separately authorized MiniH3 breakdown and adaptation. When replacing a product in a source video, stop if the target product is missing or `recast_name_left` is returned. Never substitute independent shoots without the user's agreement.

**中文**　同拍法两款鞋是两笔独立生成。人物和衣服同框才需要把两张图按顺序交给同一笔。换开头和补镜的原片只在本机剪，先看用户自己的帧号，再决定替换区间。掉线或少一笔先查原单，保留目录，用同一条取片命令继续。费用缺失记未知，不补报零。不自动重试、不自动换模型。需要重拍、字幕、正式拉片或改编时分别报价。
