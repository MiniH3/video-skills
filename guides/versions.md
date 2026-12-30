# MiniH3 pack versions

[中文](versions.zh-CN.md) · [Home](../README.md) · [First clip](../START.md) · [Recent changes](updates.md) · [Repository history](../CHANGELOG.md)

**Checked Dec 30, 2026 · Video 41 · Commerce 20** Ask your agent to read `VERSION` from the directory it loaded. Compare it with the [live manifest](https://minih3.dev/skill/latest.json). English and Chinese video packs share version numbers. The Chinese commerce pack has its own numbering. MiniMax H3 model names and Git tags are separate.

## What should I do now?

- **Video 27 or earlier, or Commerce 8 or earlier** · [Back up and upgrade manually once](../START.md#refresh). Reload and check the active version. From Video 28 and Commerce 9, the agent checks on first use in a session and asks before installing.
- **Reusing a voice sample** · Re-upload the original MP3 or M4A if you sent it before 20 Dec 2026. WAV files and photos are unaffected. [See version 27](#v27)
- **Job in progress** · Keep the ID to [check status or download](../START.md#recover). You can update a pack without ordering another clip. A new submission can incur another charge.
- **Good shots ready to edit** · Check [accepted sources and costs for each step](finish.md). To review examples first, [download six silent takes](../examples/field-test/README.md).

[41 New workflows](#v41) · [Commerce 20](#commerce20) · [40 Recover a clip](#v40) · [39 Stills and timelines](#v39) · [38 Plus-only keys](#v38) · [37 Check access and files](#v37) · [Commerce 19 Prepare photos](#commerce19) · [36 Download a batch](#v36) · [Commerce 18 Fix a product](#commerce18) · [35 Read an error](#v35) · [34 Find a clip](#v34) · [Commerce 16 Check your setup](#commerce16) · [Commerce 15 Choose a variant](#commerce15) · [33–32 Orders and charges](#v33) · [31 Country charts](#v31) · [30 Hosting and transfer](#v30) · [29–26 Editing and review](#v29) · [25–21 Delivery and queues](#v25) · [20–15 Scripts and requests](#v20) · [14–10 Docs and breakdown](#v14) · [9–3 Adaptation and references](#v9)

These are practical highlights from the [official changelog](https://minih3.dev/api-docs/en/guides/agents#changelog), which starts at version 3. Each entry links to the full note. We checked Commerce separately against the [official manifest](https://minih3.dev/skill/latest.json) and the pack itself. Older behavior can change. Check [current instructions](updates.md) and [live list prices](https://minih3.dev/api/pricing) before spending. The finishing workflow follows the documentation. [Recorded generation tests](../examples/field-test/README.md) are listed separately.

<a name="v41"></a>

## Video 41 · Shop pictures, saved details and ad results

- **Have product photos?** [Plan the five images](updates.md#listing) and confirm the cost of both scene backgrounds.
- **Making a series?** [Choose which files to reuse](updates.md#brand) from the local folder.
- **Already ran ads?** [Compare the export](updates.md#ads-report) using matching dates and objectives.

[Official notes](https://minih3.dev/api-docs/en/guides/agents#v41) · [How to check the active copy](../START.md#refresh) · [Quote the next video](api.md#quote)

<a name="commerce20"></a>

## Commerce 20 · Chinese only

Starting with a product link or swapping in your product? Install Commerce 20 in Chinese alongside Video 41 in either English or Chinese. The video pack makes the API calls. If you already have your product photos and only want [listing images](updates.md#listing), use the video pack directly.

Check the `VERSION` file in each active folder against the [official list](https://minih3.dev/skill/latest.json). Choose which steps you need. Product lookup, scene backgrounds and video generation have [separate prices](cost.md#listing).

<a name="v40"></a>

## Video 40 · Which file should I open?

[Fetch the original job](updates.md#single-file) while it is still available. Read the path the tool prints. An existing nonempty file stays in place. A different video can be saved alongside it. A zero-byte placeholder can be replaced.

Video 40 checks each download before saving it. If it receives an empty or incomplete video, it tries to download it once more for free. That does not generate a new clip. Prices stayed the same in this update.

- **Before you resume**, back up partial files. Back up any `.unchecked` copy and open it before you use or delete it. With FFmpeg the pack tries to decode the whole video. Without it the checks cover length and structure only.
- **For several shots**, [check the batch](updates.md#fetch-batch) and match the filenames to your list. If it exits with code 5, a second copy may already be there.
- **For storyboard images**, a short download is retried. [Check the original image order](storyboard.md#stills) before starting a new one.

We retrieved two earlier orders. One landed beside a different file of the same name. We interrupted the other after 128 KiB, then retrieved only the remaining bytes. Both matched the originals byte for byte.

[Official Video 40 notes](https://minih3.dev/api-docs/en/guides/agents#v40) · [Check the active pack](../START.md#refresh)

<a name="v39"></a>

## Video 39 · Can I check the framing before paying for a clip?

- [Price one image per shot](storyboard.md#stills) with `stills.py`. A two-shot plan quoted US$0.0548 on Dec 24. Images cost extra. This check stopped at the quote. To open with two people, try a first reference that already shows both, then inspect frame zero.
- [Try the hedgehog edit](finish.md#handoff) with `draft.py`. It writes a timeline, a media folder, a list and a separate SRT when supplied. Keep them together. We checked the files and timing, without testing import into a particular editor.
- [Recover a finished clip](updates.md#single-file). Slow downloads show progress while data arrives. The sample curl submission now includes `Idempotency-Key`. A lost response still calls for [checking the original job](updates.md#retry). Existing jobs do not need to be resubmitted.

[Official Video 39 notes](https://minih3.dev/api-docs/en/guides/agents#v39) · [Check the active pack](../START.md#refresh)

<a name="v38"></a>

## Video 38 · Why did my Plus-only key fail its first check?

In Video 37, omitting the model name checked the standard model. That could stop a key that only had Plus. In Video 38, `h3.py check` lists available models and the cost of five seconds. A Plus-only key can pass. To follow the product example, [check Plus directly](../START.md#check-plus). Naming an unavailable model still gives exit code 1. The check is free and keeps your photo local.

If a submission returns `permission_denied`, ask the agent to list available models, inputs and prices. Approve a change before it switches. For a Grok breakdown, [distinguish a pending job from a confirmed failure](workflow.md#resume-analysis). [Official notes](https://minih3.dev/api-docs/en/guides/agents#v38)

We retrieved the model list and public prices from the live APIs and replayed them offline with the English and Chinese Video 38 clients. The default check and explicit Plus check passed. Asking for the unavailable standard model stopped. We submitted no video for this check.

<a name="v37"></a>

## Video 37 · Can this key make the shot?

Ask your agent to [check Plus for free](../START.md#check-plus). Use a project folder outside the pack. If you have only Plus, provide a picture for each segment and choose 480p or 768p. Your key may have access to fewer models than the price list shows. Sign in to [support](https://minih3.dev/support) for setup help. Keep the key private.

[Batch downloads](updates.md#fetch-batch) save `.h3-films.json` beside your clips. For exit code 5, inspect the file named in the warning and any alternate path. Keep both until you know which one you need. Use the original ID to retrieve an existing clip without a new generation charge. [Official notes](https://minih3.dev/api-docs/en/guides/agents#v37)

<a name="commerce19"></a>

## Commerce 19 · Match a variant to each shot

Pair the Chinese commerce pack with either Video 37 pack or a newer one. Approve the variant and select an authorized image for [each shot](product-shot.md). Quote each variant separately. Already have your materials? Skip the paid lookup. [Choosing a variant and checking the cost](updates.md#shopping)

<a name="v36"></a>

## Video 36 · Download the shots that are ready

[Fetch an existing batch](updates.md#fetch-batch) within 24 hours of each clip finishing. Use one folder per batch. Keep the original task IDs and check the files before delivery. If an individual download stops, back up partial files and repeat `fetch` with the same output path. We verified two previously paid clips against their original bytes after interruption.

Ask for a total before work starts and approve each extra take. [Save your progress before a break](remake.md#pause). Request [VTT with the first subtitle order](finish.md#captions) if you need it. The [official notes](https://minih3.dev/api-docs/en/guides/agents#v36) also cover Windows key setup and preserving remake progress. Listed prices for existing endpoints stayed the same.

<a name="commerce18"></a>

## Commerce 18 · When the wrong product appears

[Compare the photo and the result](product-shot.md#product-fix) before buying another take. Ask your agent for the cost of each fix separately. A new lookup, a generation and a quality check are different orders. Connect the Chinese commerce pack to either Video 36 pack. [Release details](https://minih3.dev/api-docs/en/guides/agents#v36)

<a name="v35"></a>
<a name="commerce17"></a>

## Video 35 and Commerce 17 · Keep a receipt after an unclear reply

[Video 35](https://minih3.dev/api-docs/en/guides/agents#v35) summarizes failures. If a submission returned no usable ID, leave the folder and request key intact and [check the original order](updates.md#retry). An unreadable status or an unconfirmed cancellation is unresolved. Only use `--save-raw` in a new private file if needed for support. Never post it in an issue. Commerce 17 updated the installer.

<a name="v34"></a>

## Video 34 · Find a completed clip

[Recover the original or a saved copy](updates.md#file). If a [batch receipt is inconsistent](updates.md#batch), check accepted rows first. The pack also documents [four product lookups](updates.md#shopping) in `references/tools.md`. [Official notes](https://minih3.dev/api-docs/en/guides/agents#v34) confirm no change to API endpoints or unit prices.

<a name="commerce16"></a>

## Commerce 16 · Check the active project

With Video 34, the agent first [checks the loaded folders locally](../START.md#refresh). Keep old receipts with their original project. A fresh folder is for new work. [See the paired release](#v34)

<a name="commerce15"></a>

## Commerce 15 · Pick the version of the product you want to show

[Start with a listing](updates.md#shopping). Use a public product link to get one card. Ask for missing variants only if needed. You can also search by keyword or, with the owner's permission, by picture on 1688. [Prices vary by site](cost.md#listing). Have a product job ID? [Retrieve its result](updates.md#collect). If you already have verified facts and a photo you own, your existing workflow still works.

[Official card guide](https://minih3.dev/api-docs/en/tool_product_card_v1) · [Check your installation](../START.md#agent)

<a name="v33"></a>

## Video 33 · Check an order without sending it again

[Check the saved request](updates.md#retry). When the client cannot store a new request key or read a damaged record, it stops before uploading. With the original record in place, a matching request at least 24 hours old stops with exit 3. A missing file or different folder can still start a new order.

`list --idempotency-key` reads the original order. A broken later page leaves the total unconfirmed. An empty task ID or an unexplained missing task fails batch verification. Commerce 14 adds [English video client installation steps](../START.md#agent).

[Official version 33 notes](https://minih3.dev/api-docs/en/guides/agents#v33)

<a name="v32"></a>

## Video 32 · Recover a submission and check the amount

[Find the original job](updates.md#retry) before running another generation. Keep the private request record, read every page of charges and save each batch receipt. The client also checks local image dimensions before uploading. The official note lists no change to rates or the API.

The [download manifest](https://minih3.dev/skill/latest.json) and the commerce pack both read 13 when we checked Video 32. Its Chinese instructions pair with [either video client](../START.md#agent).

[Official version 32 notes](https://minih3.dev/api-docs/en/guides/agents#v32)

<a name="v31"></a>

## Video 31 · Find a reference by country

Commerce 12 adds the same guidance. [Ask for a country list](updates.md#country) and check which kind came back. A weekly video chart can help you study a specific market. A hashtag list can suggest a theme. Its example clips may come from anywhere. If you already have a video you can adapt, [start with that](product-swap.md).

The lookup is free. [Fetching one TikTok video](https://minih3.dev/api-docs/en/tool_fetch_tiktok_v1) is a separate billed action. The pack update does not change unit prices.

[Official version 31 notes](https://minih3.dev/api-docs/en/guides/agents#v31)

<a name="v30"></a>

## Video 30 · Hand off a plan or transfer a film

Commerce 11 arrived with hosted remakes and delivery to your own storage. [Get the offer first](updates.md#hosted). The hosted workflow and its technical checks carry no separate fee. Video segments and retries are billed. Choose `approve_each` when product details matter.

For a transfer, start with one file and confirm it opens at the destination. Keep storage credentials and upload links private. Read-only keys can see which videos were sent.

[Official version 30 notes](https://minih3.dev/api-docs/en/guides/agents#v30)

<a name="v29"></a>

## Video 29 · Finish a set of good takes

Commerce 10 adds a finishing guide. [Trim a clip, join 2–30 shots, place a voice or mix music you have rights to](finish.md). Pass a compatible result ID along after collecting the previous output. You can [upload an MP4 or MOV for breakdown](workflow.md#local). Its upload ID won't work as an editing source. Kuaishou supports [single-clip retrieval](workflow.md#kuaishou).

Each optional [product or text check](finish.md#checks) has its own charge. Review the footage yourself. In the [task list](api.md#lookup), use `billed_resolution` and `billed_seconds` when present. A read-only key can see media and usage across the account. Keep it private.

[Official version 29 notes](https://minih3.dev/api-docs/en/guides/agents#v29)

<a name="v28"></a>

## Video 28 · Check before installing

Commerce 9 added the same check. On first use in a session the agent checks for updates, asks before installing and keeps a local backup. On Video 27 or older, or Commerce 8 or older, [update manually once](../START.md#refresh).

[Official version 28 notes](https://minih3.dev/api-docs/en/guides/agents#v28)

<a name="v27"></a>

## Video 27 · Replace affected voice samples

**Upload the original again for any MP3 or M4A voice sample sent before 20 Dec 2026.** WAV files and photos are unaffected. Commerce 8 explains [how to check for music](product-shot.md#sound). `no_music` allows speech and room tone. `silent` asks for silence.

You can [submit a photo as a form file](api.md) and [recover an adaptation by ID](workflow.md#recover). For a remake, [submit the first segment alone](first-segment.md) and accept it before ordering the rest in sequence. A continuation that needs the last frame waits for the previous segment to be accepted. Check the quote for extra billed seconds on splits.

[Official version 27 notes](https://minih3.dev/api-docs/en/guides/agents#v27)

<a name="v26"></a>

## Video 26 · Correct a cut without analyzing again

Correcting a cut by hand creates a new breakdown ID. Keep both IDs. [Start an adaptation from your own text](workflow.md#text) or break down a video using its job ID. Commerce 7 explains clip checks such as black or frozen frames. For separate product and text checks see [version 29](#v29).

[Official version 26 notes](https://minih3.dev/api-docs/en/guides/agents#v26)

<a name="v25"></a>

## Video 25 · Keep a copy before storage expires

Paid storage offered 7, 30 or 90 days, priced by duration. Check the stored asset and expiry first. If you see `already_stored` or `already_extended`, verify the record. Using `again` can incur another charge.

[Official version 25 notes](https://minih3.dev/api-docs/en/guides/agents#v25)

<a name="v24"></a>

## Video 24 · Keep editable captions

[Captioning](finish.md#captions) gives you a subtitled video plus SRT and VTT files. Supply the approved script for timing. Check names and the start of the first line.

[Official version 24 notes](https://minih3.dev/api-docs/en/guides/agents#v24)

<a name="v23"></a>

## Video 23 · Choose a source clip first

Weixin Channels added single-video retrieval and a list of the latest 30 posts on a channel. Pick the right clip and confirm you have permission to use it before adapting it.

[Official version 23 notes](https://minih3.dev/api-docs/en/guides/agents#v23)

<a name="v22"></a>

## Video 22 · Find a batch after a disconnect

Submit up to 100 shots in a batch, redo one item or receive signed completion notices. After a disconnect, [look up the original submission](api.md#lookup) by its `Idempotency-Key` before trying again.

[Official version 22 notes](https://minih3.dev/api-docs/en/guides/agents#v22)

<a name="v21"></a>

## Video 21 · Check the queue before ordering again

Plus introduced queuing and cancellation before generation starts. Check `metadata.queue_position` on the original job. Verify the model and job state before trying to cancel.

[Official version 21 notes](https://minih3.dev/api-docs/en/guides/agents#v21)

<a name="v20"></a>

## Video 20 · Check who's speaking

Remake flags uncertain speakers, lines that drift from the script and crowded segments. For `line_speaker_unsure`, compare the script with the cast in the shot. Check segments flagged `crowded_segment` for missing words.

[Official version 20 notes](https://minih3.dev/api-docs/en/guides/agents#v20)

<a name="v19"></a>

## Video 19 · Look for leftovers after an edit

One `edits` request can change several existing items. Read `notices` for shots still carrying an old character, location or sign. Compare the expected length in `film_seconds` with the durations kept in `final.cuts`.

[Official version 19 notes](https://minih3.dev/api-docs/en/guides/agents#v19)

<a name="v18"></a>

## Video 18 · Start with a local photo

The official script added local file uploads and longer waits. Check the image and permission to upload before using the [terminal example](../START.md#terminal). Save the job ID and keep polling that job while the file is prepared.

[Official version 18 notes](https://minih3.dev/api-docs/en/guides/agents#v18)

<a name="v17"></a>

## Video 17 · Check which script the plan used

Remake keeps the speaker assigned in the adaptation. For `adapt_newer_version`, [recover the latest edit](workflow.md#recover) and compare it with the approved ID and version. `edits_not_in_prompt` means a change won't reach the prompt.

[Official version 17 notes](https://minih3.dev/api-docs/en/guides/agents#v17)

<a name="v16"></a>

## Video 16 · Make time for dialogue

Timing warnings for Chinese and English dialogue arrive before budget approval. Use `speech_over_length` to find the shortfall. Cut words or lengthen the shot, then quote again. A documentation correction also points to `id` for an accepted video job.

[Official version 16 notes](https://minih3.dev/api-docs/en/guides/agents#v16)

<a name="v15"></a>

## Video 15 · Check reference fields and expiry

Video submission rejects several common misspellings for reference fields. Check the [current request example](api.md). When fetching, check expiry before retrying `artifact_not_ready`. Stop on `artifact_expired`. Remake reserves last-frame guidance for continuations of the same long shot.

[Official version 15 notes](https://minih3.dev/api-docs/en/guides/agents#v15)

<a name="v14"></a>

## Video 14 · Read the docs without a key

The knowledge base moved into the public API docs. MCP `search` and `read_article` can read documentation without a key. Check permissions and pricing before using generation or other authenticated tools.

[Official version 14 notes](https://minih3.dev/api-docs/en/guides/agents#v14)

<a name="v13"></a>

## Video 13 · Choose the frame before segment one

Remake follows the source orientation by default. Set `orientation` in `start` or `plan` for a different layout. Use `quality` for the tier. Orientation locks once the first segment goes out.

[Official version 13 notes](https://minih3.dev/api-docs/en/guides/agents#v13)

<a name="v12"></a>

## Video 12 · Verify a name against the source

Breakdown can leave the original spelling blank when the source is ambiguous. Check whether a mount needs its own asset or belongs in the background. Review the context of a one-name line.

[Official version 12 notes](https://minih3.dev/api-docs/en/guides/agents#v12)

<a name="v11"></a>

## Video 11 · Keep uncertain words out of the script

Breakdown separates a tentative reading into `candidate_text`. Review flags for uneven frame rates and uncertain off-screen speech. Listen before approving dialogue. Check charges before reanalyzing an old source. Existing adaptations do not automatically follow.

[Official version 11 notes](https://minih3.dev/api-docs/en/guides/agents#v11)

<a name="v10"></a>

## Video 10 · Review the story and cast

Breakdown added acts, motifs and the basis for dialogue attribution. Use `delivery_basis` to distinguish visible speech from inference. If an adaptation folds two people into one, `split_cast` separates them.

[Official version 10 notes](https://minih3.dev/api-docs/en/guides/agents#v10)

<a name="v9"></a>

## Video 9 · Review a recipe before applying it

After breakdown, review recommended recipes and their intended effect. Confirm a choice in the adaptation brief only if you want to use it.

[Official version 9 notes](https://minih3.dev/api-docs/en/guides/agents#v9)

<a name="v8"></a>

## Video 8 · Trace references before removing a role

Adaptation added cast changes, setting changes and ways to add or split dialogue. If you get `cast_in_use`, follow the returned references to the affected shots before reassigning or merging a role.

[Official version 8 notes](https://minih3.dev/api-docs/en/guides/agents#v8)

<a name="v7"></a>

## Video 7 · Keep a series consistent

Series adaptations can share [a cast and setting across episodes](remake.md#series). Breakdown added itemized charges. Check a partial delivery before using `fill_missing` to request missing work.

[Official version 7 notes](https://minih3.dev/api-docs/en/guides/agents#v7)

<a name="v6"></a>

## Video 6 · Track the state of a prop

Breakdown can record gaze, posture, causes of actions and prop state. If a character takes a bite from an apple, the next reference should show the bite. Remake may ask for a `prop_state` image.

[Official version 6 notes](https://minih3.dev/api-docs/en/guides/agents#v6)

<a name="v5"></a>

## Video 5 · Give Plus a reference image

The pack added `minimax-h3-ref2va-plus`. Prepare at least one reference image for a direct request and one for each remake segment. [Inspect a real example](../examples/field-test/README.md) and [estimate your shot](cost.md).

[Official version 5 notes](https://minih3.dev/api-docs/en/guides/agents#v5)

<a name="v4"></a>

## Video 4 · Agree on the adaptation brief

The intake step asks about cast, place, language, duration and style. [Agree on what can change](workflow.md#adapt) before production. Breakdown also added a model choice. Check the cost before choosing.

[Official version 4 notes](https://minih3.dev/api-docs/en/guides/agents#v4)

<a name="v3"></a>

## Video 3 · Include animals in the cast

Breakdown and adaptation distinguish people, animals and anthropomorphic animals. Check additional seconds when a long shot is split. Mark the same animal's action and position on both sides of the cut.

[Official version 3 notes](https://minih3.dev/api-docs/en/guides/agents#v3)

---

[Check and upgrade](../START.md#refresh) · [Make a shot](product-shot.md) · [Fix a bad take](problems.md) · [Repository history](../CHANGELOG.md)
