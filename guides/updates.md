# What changed for MiniH3 users · MiniH3 使用变化

[中文](#中文) · [Start here](../START.md) · [By pack version](versions.md) · [Repository history](../CHANGELOG.md) · [Official changelog](https://minih3.dev/api-docs/en/guides/agents#changelog) · [Public prices](https://minih3.dev/api/pricing)

<a name="dec30"></a>

### Dec 30 · Skill pack 41: your brand and people kept, shop pictures, and which ad did better

[Account and key](../START.md#account) · [Check the loaded pack](../START.md#refresh) · [Official changes](https://minih3.dev/api-docs/en/guides/agents#v41) · [Current prices](https://minih3.dev/catalog?lang=en)

Ask your agent to read `VERSION` in the folder it loaded. Compare it with the [official list](https://minih3.dev/skill/latest.json). For these workflows, use Video 41. Commerce 20 is available in Chinese. If an update is needed, approve it first, reload, then check again.

<a name="listing"></a>

#### Make a listing from product photos

> Use MiniH3 to make a set of shop pictures for this product. Tell me the price first.

Start with one to three photos of the same product. You get five images. The cutout goes on white and in two scenes. The detail view is a close-up cropped from your photo. The size guide has lines and blank spaces for you to fill in the measurements. Check the edges and label against the item.

For this workflow, your photos stay on your computer. Only the words describing the backgrounds go to MiniH3. You pay only for the two AI backgrounds. Check the total before approving them.

The product photo needs a plain background in a different colour from the product.

<a href="../assets/pack41/pack41-listing-en-v1.png"><picture><source media="(min-width: 560px)" width="450" height="511" srcset="../assets/pack41/pack41-listing-en-v1.png"><source media="(min-width: 450px)" width="360" height="409" srcset="../assets/pack41/pack41-listing-en-v1.png"><source media="(min-width: 390px)" width="306" height="348" srcset="../assets/pack41/pack41-listing-en-v1.png"><source media="(min-width: 360px)" width="276" height="314" srcset="../assets/pack41/pack41-listing-en-v1.png"><img src="../assets/pack41/pack41-listing-en-v1.png" width="232" height="264" alt="Illustration of five listing images. You pay only for the two AI backgrounds."></picture></a>

<a name="brand"></a>

#### Reuse brand and character details

> Use MiniH3 to remember my brand: I will tell you the name, colours, tone and words never to use.

Save the words and pictures for your brand, characters and series in `minih3-kit/` on your computer at no charge. For the next video, review the selected files before allowing an upload. MiniH3 deletes its copies of the uploaded files after 24 hours. See the [data policy](https://minih3.dev/legal/en/data) for how MiniH3 handles the text of your request.

A person still differs a little from video to video, and the subtitle font cannot be chosen.

<a href="../assets/pack41/pack41-kit-en-v1.png"><picture><source media="(min-width: 560px)" width="450" height="511" srcset="../assets/pack41/pack41-kit-en-v1.png"><source media="(min-width: 450px)" width="360" height="409" srcset="../assets/pack41/pack41-kit-en-v1.png"><source media="(min-width: 390px)" width="306" height="348" srcset="../assets/pack41/pack41-kit-en-v1.png"><source media="(min-width: 360px)" width="276" height="314" srcset="../assets/pack41/pack41-kit-en-v1.png"><img src="../assets/pack41/pack41-kit-en-v1.png" width="232" height="264" alt="Illustration of the local folder. Only the approved bag photo is uploaded."></picture></a>

<a name="ads-report"></a>

#### Compare ads after a campaign

> Here is the table from my ad manager. Tell me which video did better.

Open an export from your ad manager on your computer. Compare the same objective over the same dates. The local comparison is free. If there is too little evidence, leave the result undecided.

Ad managers export many kinds of tables, and we have not tried them all.

<a name="pricefirst"></a>

### Ask the price of a video before you send it, and set a limit

Use the API key you normally submit videos with. With permission to send the inputs, send the same video request to [`POST /v1/videos/quote`](https://minih3.dev/api-docs/en/quote_video). It costs nothing and starts no job. Each account can request up to 60 quotes a minute. The price is current. Balance and availability are checked on submission.

At submission, put your approved USD amount in `X-MiniH3-Max-Price-Usd`. It caps one video or the total of one batch request. Three separate submissions have three separate limits. This header covers videos only. For video edits, the quote is a maximum and the difference is refunded based on actual duration.

The price can equal the limit. If the whole request gets `412 price_above_limit`, no jobs start and you pay nothing. If just one item in a batch gets that error, check the other receipts before retrying. Read the current price in `error.details` before deciding. A timeout is different. [Check the original job](api.md#lookup) before retrying.

**Try it** · [Quote one video before paying](api.md#quote) · [Check the actual charge](api.md#bill)

<a name="allatonce"></a>

### Several mistakes in a tool request are listed together

Tools report most incorrect fields together at no charge. Seconds, days and stages can still appear one at a time.

<a name="longline"></a>

### A very long line no longer sends the whole segment back

If a line has no full stop and runs past the end of the shot, the plan shows which words would be cut. You can shorten the line or, where possible, split it across two shots. If you accept the cut, those words will be left out. You can decide before you pay.

<a name="ticketname"></a>

### Product names and links in tickets, and a username you can change

You can include the product name and link in a [support ticket](https://minih3.dev/support). Leave out keys and private links. Change your username in your console profile. Signing out of the console also signs you out of the site.

<a name="dec28"></a>

### Dec 28 · Wallet, sign-up and H3 picture references

You can keep your current keys and skill packs. [Sign up and create a key](../START.md#account) · [First shot](../START.md#first-ask) · [Catalog](https://minih3.dev/catalog?lang=en)

**Topping up is smoother, and you see whether the money arrived**　Payment opens in the same tab. When you return to your [wallet](https://minih3.dev/wallet) after paying or cancelling, you can see whether your balance was credited and whether you were charged. Check both before trying again.

**Sign-up, sign-in and password reset open much faster**　On a slow connection the form appears sooner. Enter your email, verification code and password, or use Google at the top. You go straight to the console after sign-up.

**If a picture is missing, you are told at once**　If you attach two pictures but ask for `<Picture 3>`, MiniH3 tells you what’s missing. No job is created and you aren’t charged for that request. Add the third picture or fix the number.

<a name="picture-number"></a>

[Try on the sunglasses](../examples/remixes/README.md#frame-fit). Upload the model first, then the product. Refer to the sunglasses as `<Picture 2>`.

<img src="../examples/remixes/inputs/adult.jpg" width="30%" alt="Picture 1 · Fictional adult"> <img src="../examples/remixes/inputs/accessories.jpg" width="30%" alt="Picture 2 · Glasses on the table"> <img src="../examples/remixes/frame-fit-c.jpg" width="30%" alt="Made with AI · The lenses light up">

*Made with AI · The model is fictional. The image on the right is a frame from the MiniH3 video.*

The [H3 video API](https://minih3.dev/api-docs/en/create_video) can’t use a reference video. A prompt with `<Video 1>` is rejected at no charge. To reuse a clip’s timing, [make a shot list](breakdown.md) first. Check the price for that separate step.

If the request timed out, [look up the original job](#retry) before trying again.

**Dec 27 · GitHub catalog**　[26 takes with cut points](../examples/remixes/README.md) · [Check for the 50 IDs](../CHANGELOG.md#studies). Same 0.3.0 client. Official packs have their own version numbers.

[New in this repository · Case skill 0.3.0](../CHANGELOG.md#cases) · [仓库新增案例技能，官方包另计](../CHANGELOG.zh-CN.md#cases)

**Dec 24 · [Video 40](versions.md#v40)**　[Keep your original](#single-file) · [Check another filename](#fetch-batch)

**Dec 24 · [Video 39](versions.md#v39)**　[Price storyboard images](storyboard.md#stills) · [Hand off a clip and subtitles](finish.md#handoff) · [Resume a download](#single-file)

**23 Dec · Only have Plus?** The default check in [Video 38](versions.md#v38) can pass. [Verify Plus directly](../START.md#check-plus) before trying the product example. Give each segment a photo and select 480p or 768p. Older clients can use the API check.

**23 Dec 2026 · Help before you have a key.** Sign in to [MiniH3 support](https://minih3.dev/support) without a key, an agent or a positive balance. Check the same page for replies. If your agent already has an API key, the [ticket tool](https://minih3.dev/api-docs/en/tool_ticket) is still available. Never paste the key into a ticket.

**Checked 28 Dec 2026 · Video pack 40 · Commerce pack 19.** Those earlier checks apply to the examples below. [Check the active version](../START.md#refresh) before a project. Ask before installing an update. The links below always point to the official downloads. The project index has a separate [survey date](../research/survey.md).

[Video in English](https://minih3.dev/skill/minih3-video-en.tar.gz) · [Video in Chinese](https://minih3.dev/skill/minih3-video.tar.gz) · [Commerce in Chinese](https://minih3.dev/skill/minih3-ecommerce.tar.gz)

[Download a batch](#fetch-batch) · [Find a finished clip](#file) · [Check a batch](#batch) · [Choose a variant](#shopping) · [Get my product result](#collect) · [Check my video order](#retry) · [Country charts](#country)

<a name="single-file"></a>

### Dec 24 · The job finished. Where is the file?

`completed` means rendering finished. [Fetch the original job](../START.md#recover) and note the expiry time and file path. On slow transfers, Video 40 reports progress after about 20 seconds, then about once a minute while bytes arrive. Keep `.part` and `.part.json` together.

**Before retrying**, copy the existing video and both temporary files to a safe place. Even a complete clip can still have a `.part` name. If you lack FFmpeg and the original expires, a retry can leave you without that temporary copy. Keep the backup. Resume in the original directory with the same job ID.

- **A filename is already in use.** Read the path printed by Video 40. A different clip can be saved beside the earlier one. A zero-byte placeholder can be replaced. Play the first and last seconds and listen through once.
- **A file ends in `.unchecked`.** It still needs review. FFmpeg lets the pack try to decode the whole video. Without it, the pack checks length and structure only. Check the video yourself before delivering it.
- **A single fetch exits with code 3.** The pack could not confirm a complete download. Check the expiry and try `fetch` again later. Use the original job ID. If it still fails, [contact support](https://minih3.dev/support). A new submission can cost money.

<a name="fetch-batch"></a>

### Dec 23 · I need the finished clips from a batch

Use **Video 40** and the account that submitted the batch. [Set up the CLI and key](../START.md#terminal). Copy the whole block into your terminal. At the prompt, enter the original batch name. Choose a different empty output folder for each batch. Back up partial files before a retry. This only retrieves existing videos. It does not start generation.

```sh
H3="$HOME/.local/share/minih3/minih3-video-en/scripts/h3.py"
printf 'Original batch name > '
read -r batch_name && test -n "$batch_name" &&
  python3 "$H3" fetch --batch "$batch_name" --out ./batch-01
```

- **Some clips are still running.** Keep the folder and repeat the same download later. Each clip expires 24 hours after it finishes. Check the attempts against [the original list](#batch).
- **Exit code 5.** Read the filenames in the warning. For batches, versions 37 through 40 leave a questionable file intact. If the correct clip is available and a spare name is free, it can save another copy. Open that file first. Keep the originals and `.h3-films.json` private. If a file has no record and the original has expired, inspect it yourself. Move aside only files you know are wrong. Repeat `fetch` for missing clips. Do not run `submit` or `batch` for a download.
- **Still on Video 36?** That version skips nonempty files with matching names. Use a new empty folder for each batch and verify the contents yourself.
- **One download stopped.** Back up the temporary files. Retry [the same job](../START.md#recover) with the same destination. If it has expired, [look for a copy](#file).

Using Video 37, we recovered two existing paid clips after a dropped transfer and a restart. Both matched the original files byte for byte. In controlled batch tests with real footage, Video 37 flagged both a five-byte placeholder and a changed file of the same size. [What changed](versions.md#v37)

<a name="tool-status"></a>

### Dec 23 · The service restarted. Can I still get my result?

Start with [your local copy](../examples/minih3/README.md#resume). The [current service](https://minih3.dev/api-docs/en/tool_job) lets you collect an async result with the original ID for 24 hours after completion, even across a restart. This applies to jobs submitted after 23 Dec 2026 at 07:23:18 UTC+8. Two older orders we had collected returned 404 within nine hours. If a paid result is missing, contact support before placing another order. If you see `503 job_lookup_failed`, wait and check that ID again. For `500 job_interrupted`, [check the charge first](workflow.md#recover-tool). Keep your own copy once you have it.

This service update also keeps spaces in highlighted captions. Check the spacing around names in the [captioned video](finish.md#captions). The restart cases were tested offline in the repository example. The caption styling change comes from the service team's notes.

<a name="analysis"></a>

### Dec 23 · My shot list is still running. Should I submit again?

**Keep the original job.** If the same [breakdown](https://minih3.dev/api-docs/en/tool_breakdown_v1) is running or waiting for collection, a duplicate submission returns `409 breakdown_in_progress` at no charge. With an async job, use `error.details.job_id` to [check the earlier analysis](workflow.md#resume-analysis). First collection can still charge for the work delivered. If you already have the ID, go straight to that step.

**Grok breakdown ended with `breakdown_failed`.** Check the [official failure rule](https://minih3.dev/api-docs/en/guides/agents#v38) and your usage. The failed attempt is free. Avoid repeating the request. To try the default analyzer, remove `"model": "grok"`, quote the new attempt and get approval. For a timeout or a pending job, look up the original first.

For a synchronous call that disconnected before the result was returned, [the result is lost and the call is free](https://minih3.dev/api-docs/en/guides/remake-flow). Wait for it to end and check usage. Use [async mode](workflow.md#breakdown) for your next approved analysis. Check [file limits](workflow.md#video-limits) first.

These are service changes. The breakdown changes were independent of the pack release. Listed prices stayed the same. To get the new receipt checks, use [the current example](../examples/minih3/README.md#resume) in the same private folder.

<a name="file"></a>

### Completed, but I have no file

**Keep the job ID.** Check the [original job and charge](../START.md#recover) in the account you used. A missing download can still be a paid, completed video.

- **`completed` and still within `expires_at`.** Check your output folder for the same ID. If the file is missing, [download that job](api.md#download). The original is kept for 24 hours after completion.
- **HTTP 409 with `artifact_not_ready` on download.** Wait for `Retry-After` only if the wait ends before expiry. Retry the download only. If you cannot check the expiry, check the job first.
- **HTTP 410 or the original has expired.** Stop retrying. The original charge stands. Look for an existing copy below.

**Already requested a transfer?** Find the same video in [your exports](https://minih3.dev/api-docs/en/exports_list), then [check its `export_id`](https://minih3.dev/api-docs/en/export_get) and open the destination file. For an earlier `store-v1` copy, [list saved assets](https://minih3.dev/api-docs/en/assets_list) and [get a fresh link](https://minih3.dev/api-docs/en/asset_get) for an active asset. Check other local project folders too. Keep private links out of shared logs. A new generation needs a new spending decision.

<a name="batch"></a>

### My batch exited with code 4

Video 34 reports an inconsistent receipt if a row lacks `attempt` or the `accepted` and `refused` counts are missing or inconsistent. **Some rows may already have been charged.** Keep the input list and all `.tasks*.json` receipts. Ask your agent to look up [the original batch](https://minih3.dev/api-docs/en/create_video_batch) with `GET /v1/videos?batch=…`, substituting the original name. Follow [all pages](https://minih3.dev/api-docs/en/list_videos) and match each row and attempt to its job and charge. Leave anything you cannot match open. Do not rerun the whole batch.

We checked both official clients with controlled download and batch responses, without submitting paid jobs. [Video 34 release notes](https://minih3.dev/api-docs/en/guides/agents#v34)

<a name="shopping"></a>

### I have a listing, no product photo yet

**Start with one product page.** A [product card](https://minih3.dev/api-docs/en/tool_product_card_v1#from-a-link) can tell you which colors have a photo and which prices are missing. If you already have verified facts and your own photo, [make the shot](product-shot.md) without buying product data.

1. [Create a limited key](../START.md#account) with access to the selected tool. Keep it on your machine. [Load the Chinese commerce pack with either video pack](../START.md#agent). Check that the agent actually sees Commerce 19 and Video 40, or review [what has changed since](https://minih3.dev/skill/latest.json). Ask before updating a working project.
2. [Check the price for your site](cost.md#listing). Use a full, public product page for one item. Remove tracking and private information. Short links, search results and store pages do not qualify. The link goes to an outside data service.
3. Give your agent the request below. Send the cleaned link only after deciding it may leave your device. If you prefer writing code, follow the [API example](https://minih3.dev/api-docs/en/tool_product_card_v1). Pick one route.

> Quote one product card for my listing. Wait for permission before sending anything. If I approve, request only that card asynchronously. Save the job ID privately and retrieve the same result. Show the returned market, currency, time and minimum order. For each variant, show its own photo availability, price type and missing fields. Stop there. Ask me which variant I want. No search, extra lookup, image download, upload or video yet.

**Check the card.** Match the market and currency before writing the script. Use `strict_market: true` to reject a mismatched market. Compare single, group, quantity tiers, original, discounted and shipping amounts separately. A missing price stays blank. A delivered card can cost money even when a variant lacks a price. Check image rights separately. Confirm permission and use a verified local image for [one photo](product-shot.md) or [a swap](product-swap.md).

**A variant is missing.** Only Taobao and AliExpress offer [a fill](https://minih3.dev/api-docs/en/tool_product_variants_v1). Use your delivered `card_id` within 24 hours, with `async: true`. Omit the URL and market settings. Taobao requires asynchronous requests even for an existing card. You pay the extra fee only if `added` lists new data. Sending a URL instead can buy a new card. On `nothing_more_to_fetch`, review the gaps with the seller.

**Still looking?** A [keyword search](https://minih3.dev/api-docs/en/tool_product_search_v1#then-card) sends the terms outside MiniH3. Each page with candidates costs extra. Only 1688, Pinduoduo, JD and Taobao offer another page. Use the returned `next_cursor` only after approving its cost. Check a listing only after picking one. [Picture search](https://minih3.dev/api-docs/en/tool_product_image_search_v1#consent) is limited to 1688, up to five candidates. It sends the image to an outside service. Get the picture owner's explicit permission first. Candidates and their listed prices need verification.

<a name="collect"></a>

#### I sent a request. Should I send it again?

**Keep the original ID.** For all four tools use `"async": true`. Save the `pd_` job ID from HTTP 202. [Check that same ID](https://minih3.dev/api-docs/en/tool_job) with `GET /v1/tools/jobs/{job_id}`, at least ten seconds apart. Follow a longer `Retry-After`. The first delivery of a billable result can charge the account. Use a key that may incur that charge. Keep the result privately and [check actual usage](https://minih3.dev/usage-logs). Collect and save finished jobs promptly during the 24-hour window. Uncollected results still count toward the three-job limit.

[If the service restarts](#tool-status), use the same `pd_` ID within the retention window.

- `403 insufficient_user_quota` at collection means the balance was checked again. If you choose to fund it, use the same ID before expiry. First delivery can still charge once. If this happened on submission, first check whether a job exists.

- `no_candidates` means an empty, unbilled page. `job_not_found` can mean expiry. Check usage before another order.
- `unknown tool` means stop and check availability. Ask the seller for the exact variant, a cleared photo, verified claims and price conditions. Enter only facts they can confirm.
- No ID after a timeout? Check the original request and usage. Do not submit again automatically.

We checked the official docs and prices and tested pairing Commerce 19 with each Video 40 pack in a temporary project. The examples here do not claim a live order on every site.

<a name="retry"></a>

### Did my submission go through?

**No reply to a curl video submission?** The Video 40 example includes `Idempotency-Key`. It applies for 24 hours with the same account, key and unchanged request, including the image URL. Look for the original job first. If the old example omitted the key or you lost the record, check the job list and usage. A new key can start a new paid job.

For `h3.py submit` keep `.h3-submits.json` in the original working directory. [Find the original job](../START.md#recover) before a retry. `list --idempotency-key` takes the original request key, never your API key. Keep command arguments private. With `unresolved`, wait. `not_found` can mean an expired key.

Video 33 and 34 stop for a damaged record, a failed initial save or a matching recorded request at least 24 hours old. **A missing file, another directory or `--new` can start a separate paid job.** Follow `--after` for every page of charges. Leave the total open if any page or receipt is missing. [Versions 32 and 33](versions.md#v33)

<a name="country"></a>

### Video 31 and Commerce 12 · Find a reference by country

The [TikTok list](https://minih3.dev/api-docs/en/tool_trending) is free. Check whether you got the weekly video chart or a hashtag list. Example videos under a hashtag can come from other countries. [Retrieving a clip](https://minih3.dev/api-docs/en/tool_fetch_tiktok_v1) is a separate charge and requires rights. Skip this if you already have a reference.

<a name="hosted"></a>

### Video 30 and Commerce 11 · Hand off a remake or send a finished file

**Have a plan already?** Ask your agent for an offer first. “Use my approved plan. Show the remaining segments, their total cost and where I'll review each one. Stop at the offer.” If you have only a photo, [start with a single shot](product-shot.md).

1. Use the `run` from `remake-v1` at `plan`. For [a free offer](https://minih3.dev/api-docs/en/guides/hosted-remake#offer), provide the spending cap `limit_usd` and omit `confirm`. Compare `quote.usd` for the remaining segments with that cap. Keep earlier costs separate. If you have approval for one segment only, stay at the offer.
2. **Choose where to review.** Use `approve_each` to check a product, face or line yourself after every segment. The default `approve_first` can continue without a second review once the first segment is accepted. Explicit `auto` skips even the first stop and can trigger a paid retry on a technical failure. [Compare review modes](https://minih3.dev/api-docs/en/guides/hosted-remake#modes).
3. **Start only with approval.** A confirmed `start` can submit paid videos. Each segment and redo counts toward the cap. The included technical checks do not verify product identity or likeness. Save `hosted_id` privately, use `get` to inspect progress and accept only the take you watched. If the start reply is lost, follow the [same-run recovery instructions](https://minih3.dev/api-docs/en/tool_remake_hosted_v1). Don't create a second run.

**Just need the file in your own storage?** You can use [transfer](https://minih3.dev/api-docs/en/exports_create) independently. Make one private, time-limited upload link locally for one file. Keep storage credentials on your machine. [Send one video first](https://minih3.dev/api-docs/en/guides/own-storage#first) and [check delivery](https://minih3.dev/api-docs/en/export_get). Open it in your storage before sending a batch. A length check confirms byte count only. MiniH3 lists transfer as free. Your storage provider may charge for requests and space.

[Official version 30 notes](https://minih3.dev/api-docs/en/guides/agents#v30) · [Who can see transfers](https://minih3.dev/api-docs/en/guides/start-and-billing#read-only-key) · [Check your active version](../START.md#refresh)

We verified the pack files and public API instructions. We haven't started a paid hosted run or sent files to a storage provider for this guide.

### Video 29 and Commerce 10 · Finish the shots you already have

- **A video on your computer.** [Upload a permitted MP4 or MOV privately](workflow.md#local) and pass its `upload_id` to breakdown. For a permitted public Kuaishou video, [retrieve a single clip](workflow.md#kuaishou) first. Retrieval and analysis have separate prices.
- **A few good shots.** [Join the shots and mix your own audio](finish.md). Each tool needs a compatible input. Claim the video result before reusing its ID. A local upload for analysis cannot go straight into the editor.
- **A label that has to match.** [Estimate the optional product and text checks](finish.md#checks) separately. Review the footage yourself even if the tool flags nothing.
- **Checking a bill.** [Look up billed seconds and resolution](api.md#lookup) when available. A [read-only key](https://minih3.dev/api-docs/en/guides/start-and-billing#read-only-key) can see account-wide media and usage. It cannot upload, run tools or collect their results.

**What we checked.** Both video pack installers, the read-only client estimate and billing fields on past video requests were checked separately. The editing, retrieval and optional checks here follow the official API documentation. They have not been tested as a paid end-to-end edit for this guide.

[Official version 29 notes](https://minih3.dev/api-docs/en/guides/agents#v29) · [See a complete workflow](https://minih3.dev/api-docs/en/guides/product-line) · [Choose a scene](../catalog/scenes.md)

### Get update checks on your next project

If you have Video 27 or earlier, or Commerce 8 or earlier, [upgrade manually once](../START.md#refresh). Starting with [Video 28 and Commerce 9](https://minih3.dev/api-docs/en/guides/agents#v28), the agent checks at first use in a session and asks before installing. An old copy stays on your machine. Compare `VERSION` with [the live manifest](https://minih3.dev/skill/latest.json) without a key. This change leaves API pricing unchanged. If a job is already running, keep its ID and [resume with status or fetch](../START.md#recover). There is no need to order a second clip to update the pack.

<a name="features"></a>

### Video 27 and Commerce 8 · Do I need to change anything?

- **Re-upload older audio first.** If you uploaded an MP3 or M4A before 20 Dec 2026, upload it again from your original file. Those uploads could be incomplete. WAV files and pictures are unaffected. The upload limit is now 2 GB per account.
- **Using a local photo?** The [single-file API example](api.md) sends one image in the video request. The [480p terminal example](../START.md#terminal) still takes a local file and handles uploads for you. [Check settings](https://minih3.dev/api-docs/en/guides/openai-tools#settings) before trying a third-party client.
- **Lost an edit response?** [Look up the latest adaptation](workflow.md#recover) with the adaptation ID. A saved record ID retrieves that particular version. Check which fields actually changed before generating.
- **Remaking several segments?** [Review and accept the first segment](remake.md#episode) before submitting the rest in order. If the next segment continues the same shot, accept the preceding segment and retrieve its last frame first. A long segment can split. Check the new quote, which includes up to one extra billed second per split. Compare close-ups to the reference yourself.
- **Need room sound without music?** [Choose the right sound check](product-shot.md#sound) and listen to the flagged interval. An optional paid check can miss a cue. The commerce pack now explains how to verify the result.

The feature list follows [the documented changes in video pack 27](https://minih3.dev/api-docs/en/guides/agents#v27). An API request format alone cannot establish compatibility with every app. The [live changelog](https://minih3.dev/api-docs/en/guides/agents#changelog) covers releases after this review.

## 中文

<a name="dec30-zh"></a>

### 12 月 30 日 · 技能包第 41 版：记住你的品牌和人物，做上架图，投完看哪条好

[开通与建密钥](../START.zh-CN.md#account) · [核对实际加载版本](../START.zh-CN.md#refresh) · [官方变化](https://minih3.dev/api-docs/zh/guides/agents#v41) · [查价](https://minih3.dev/catalog?lang=zh)

先让 AI 智能体读出实际加载目录的 `VERSION`，与[官方清单](https://minih3.dev/skill/latest.json)核对。这三个用法看视频包 41，电商包 20 只有中文版。如果要更新，先确认再安装，重新加载后再核一遍。

<a name="listing-zh"></a>

#### 用商品照片做上架图

> 用 MiniH3 给这个商品做一套上架图，先告诉我要多少钱。

给同一件商品的 1 到 3 张照片，做五张上架图。白底主图和两张场景图里的商品从原图抠出，细节图从照片里裁。尺码图画好尺寸线、留出空位，数字由你自己填。拿实物核对边缘和包装文字。

做这套上架图时，照片留在你的电脑上，发给 MiniH3 的只有描述背景的文字。只有两个 AI 背景收费。先看合计，确认后再做。

商品照片的背景要干净，颜色跟商品不同，才抠得好。

<a href="../assets/pack41/pack41-listing-zh-v1.png"><picture><source media="(min-width: 560px)" width="450" height="511" srcset="../assets/pack41/pack41-listing-zh-v1.png"><source media="(min-width: 450px)" width="360" height="409" srcset="../assets/pack41/pack41-listing-zh-v1.png"><source media="(min-width: 390px)" width="306" height="348" srcset="../assets/pack41/pack41-listing-zh-v1.png"><source media="(min-width: 360px)" width="276" height="314" srcset="../assets/pack41/pack41-listing-zh-v1.png"><img src="../assets/pack41/pack41-listing-zh-v1.png" width="232" height="264" alt="五张上架图的流程示意。只收两个 AI 场景背景的费用。"></picture></a>

<a name="brand-zh"></a>

#### 复用品牌和人物资料

> 用 MiniH3 记住我的品牌：我告诉你名字、颜色、口吻和不能说的词。

品牌、人物和系列的文字与图片免费保存在自己电脑的 `minih3-kit/` 里。下次开拍，核对这次要用的文件，同意后再上传。MiniH3 在 24 小时后删除收到的文件副本。请求里的文字按[隐私条文](https://minih3.dev/legal/zh/data)处理。

同一个人在不同的片里仍会有小差别，字幕的字体不能指定。

<a href="../assets/pack41/pack41-kit-zh-v1.png"><picture><source media="(min-width: 560px)" width="450" height="511" srcset="../assets/pack41/pack41-kit-zh-v1.png"><source media="(min-width: 450px)" width="360" height="409" srcset="../assets/pack41/pack41-kit-zh-v1.png"><source media="(min-width: 390px)" width="306" height="348" srcset="../assets/pack41/pack41-kit-zh-v1.png"><source media="(min-width: 360px)" width="276" height="314" srcset="../assets/pack41/pack41-kit-zh-v1.png"><img src="../assets/pack41/pack41-kit-zh-v1.png" width="232" height="264" alt="本机目录示意。本次只授权上传一张背包照片。"></picture></a>

<a name="ads-report-zh"></a>

#### 投放后比较广告

> 这是广告后台导出的表，帮我看哪条片效果好。

在自己电脑上打开广告后台导出的表。先对齐日期和投放目标，再比较视频表现。本机分析不收费。样本太少就先不选赢家。

广告后台的导出格式很多，我们没有全部试过。

<a name="pricefirst-zh"></a>

### 提交视频以前，可以先问价钱，也能设上限

用平时提交视频的 API 密钥。先确认可以发送这些素材，再把同一份视频请求发给 [`POST /v1/videos/quote`](https://minih3.dev/api-docs/zh/quote_video)。问价不收费、不排队，每账号每分钟最多 60 次。报价反映当前价格，提交时才检查余额和能否受理。

提交时把同意的美元上限写入 `X-MiniH3-Max-Price-Usd`。单条管这一条，一次批量提交管整份清单的合计。分三次各交一条，上限就分别计算。限价只适用于视频。修改视频时，报价是最多扣多少，完成后按实际长度退差额。

价格等于上限可以提交。整份请求被 `412 price_above_limit` 拒绝时，不建单、不扣费。若只有批次中的某一条报这个错，先核对其他条目的回执，别重交整批。看 `error.details` 里的现价再决定。连接中断时先[查原单](api.md#lookup)，不要当作限价拒绝。

**自己试**　[提交前问价](api.md#quote) · [核对实扣](api.md#bill)

<a name="allatonce-zh"></a>

### 工具里填错几处，一起告诉你

工具会一起列出大部分填错的字段，不收费。秒数、天数、阶段仍可能逐项提示。

<a name="longline-zh"></a>

### 一句台词太长，不再整段退回

一句台词没有句号，一镜放不下时，计划里会标出要剪掉的句尾。你可以改短，能拆镜头时也可以分成两镜说完。选用裁短的版本，标出的字就不会念出来。做决定时还没收费。

<a name="ticketname-zh"></a>

### 工单里可以写商品名和链接，用户名也能改了

写[工单](https://minih3.dev/support)可以填商品名和商品链接。不要附密钥或私密链接。在控制台个人资料里可以改用户名。退出控制台时，网站也会一起退出。

<a name="dec28-zh"></a>

### 12 月 28 日 · 钱包、注册和 H3 参考图

现有密钥和技能包可继续用。 [开通与建密钥](../START.zh-CN.md#account) · [第一镜](../START.zh-CN.md#first-ask) · [价格](https://minih3.dev/catalog?lang=zh)

**充值更顺，有没有到账看得见**　付款页在当前标签页打开。付完或取消后回到[钱包](https://minih3.dev/wallet)，就能看到钱有没有到账、有没有扣款。先核对结果，再决定是否重试。

**注册、登录、忘记密码，页面打开快很多**　网速慢时，也能更早看到表单。用邮箱注册，填邮箱、验证码和密码，或选最上面的 Google 登录。注册完直接进控制台。

**图没给全，马上告诉你**　只传了两张图，提示词却写了 `<Picture 3>`，MiniH3 会指出缺少第 3 张图。这次请求不建任务、不扣费。补齐图片或改对编号，再提交。

<a name="picture-number-zh"></a>

[墨镜试戴](../examples/remixes/README.zh-CN.md#frame-fit)只传两张图。图 1 是模特，图 2 有墨镜，指定墨镜就写 `<Picture 2>`。

<img src="../examples/remixes/inputs/adult.jpg" width="30%" alt="图 1 · 虚构成年人物"> <img src="../examples/remixes/inputs/accessories.jpg" width="30%" alt="图 2 · 桌上有副眼镜"> <img src="../examples/remixes/frame-fit-c.jpg" width="30%" alt="AI 生成的成片 · 镜片亮起">

*AI 生成 · 模特为虚构人物。右侧是 MiniH3 成片截图。*

[H3 视频生成接口](https://minih3.dev/api-docs/zh/create_video)不接收视频参考。写了 `<Video 1>`，系统会拒绝这次请求，告诉你怎么改，不扣费。想借一段视频的节奏，先确认[拉片](breakdown.md#中文)的费用，再拆镜头。

如果只收到了超时提示，先[查原单](#retry-zh)，避免重复付费。

**12 月 27 日 · GitHub 案例更新**　[26 条实片和建议剪点](../examples/remixes/README.zh-CN.md) · [核对 50 个编号](../CHANGELOG.zh-CN.md#studies)。客户端仍是 0.3.0。官方技能包按下面的版本说明核对。

[快速开通和使用](../START.zh-CN.md) · [按技能包版本查](versions.zh-CN.md) · [仓库历史](../CHANGELOG.zh-CN.md) · [官方更新记录](https://minih3.dev/api-docs/zh/guides/agents#changelog) · [公开价](https://minih3.dev/api/pricing)

**12 月 24 日 · [视频包 40](versions.zh-CN.md#v40)**　[按原单取回成片](#single-file-zh) · [核对另存文件](#fetch-batch-zh)

**12 月 24 日 · [视频包 39](versions.zh-CN.md#v39)**　[先问分镜图多少钱](storyboard.md#stills-zh) · [把成片和字幕交给剪辑师](finish.md#handoff-zh) · [下载中断后续取](#single-file-zh)

**12 月 23 日 · 只开了 Plus？** [视频包 38](versions.zh-CN.md#v38) 的默认检查可以通过。拍示例前仍要[免费确认 Plus](../START.zh-CN.md#check-plus)。每段准备一张图，选 480p 或 768p。旧包无法检查时可直接查 API。

**12 月 23 日 · 没有密钥也能求助。** 登录 [MiniH3 客服](https://minih3.dev/support) 就能提问，无需 AI 智能体，余额为零也可以。请回到同一页看回复。已配置密钥的智能体仍可使用[工单工具](https://minih3.dev/api-docs/zh/tool_ticket)。别把密钥写进工单。

**2026 年 12 月 28 日核对 · 视频包第 40 版 · 电商包第 19 版。** 这次核对的是下文中的旧例。开新项目前请[核对实际加载的版本](../START.zh-CN.md#refresh)，安装更新前先征求同意。以下入口始终指向官网提供的包。[项目索引的调研日期](../research/survey.md)另计。

[中文视频包](https://minih3.dev/skill/minih3-video.tar.gz) · [英文视频包](https://minih3.dev/skill/minih3-video-en.tar.gz) · [中文电商包](https://minih3.dev/skill/minih3-ecommerce.tar.gz)

[找已完成的片子](#file-zh) · [核对批量回执](#batch-zh) · [看款式](#shopping-zh) · [取商品结果](#collect-zh) · [查视频原单](#retry-zh) · [地区榜单](#country-zh)

<a name="single-file-zh"></a>

### 12 月 24 日 · 已完成，文件怎么还没到？

`completed` 表示生成结束。用[原编号取片](../START.zh-CN.md#recover)，记录有效期和文件路径。传输较慢且持续收到数据时，40 版约在第 20 秒报进度，随后约每分钟更新。把 `.part` 和 `.part.json` 留在一起。

**重取前先备份。** 把已有视频和两个临时文件复制到别处。下载完的片子可能仍叫 `.part`。如果电脑没有 FFmpeg，原片又过了有效期，重取可能丢失这份暂存片。保留备份，在原目录按原任务号续取。

- **已经有同名文件。** 看视频包 40 打印的路径。不同的成片可能另存到了旁边。零字节占位文件可能被替换。打开正确副本，核对开头和结尾，再听一遍声音。
- **文件名带 `.unchecked`。** 这份文件仍待核验。有 FFmpeg 时会尝试解码整条片子。没有时只核长度和结构。交付前请亲自播放检查。
- **单条取片退出码为 3。** 还没确认取到完整视频。核对有效期，稍后按原任务号再运行 `fetch`。仍失败就[联系支持](https://minih3.dev/support)。重新提交可能再收费。

<a name="fetch-batch-zh"></a>

### 12 月 23 日 · 怎么把整批做好的片子取回来？

用**视频包 40** 和提交时的账号。[准备命令行和密钥](../START.zh-CN.md#terminal)，把整段命令复制到终端，看到提示后输入原批次名。每批第一次下载都单独选个空目录。再次取片前先备份临时文件。这条命令只取已有结果，不会重新生成。

```sh
H3="$HOME/.local/share/minih3/minih3-video/scripts/h3.py"
printf '输入原批次名 > '
read -r batch_name && test -n "$batch_name" &&
  python3 "$H3" fetch --batch "$batch_name" --out ./batch-01
```

- **还有几条没做完。** 保留目录，过会儿重跑同一条下载命令。每条片子从完成起各保留 24 小时。用[原清单和回执](#batch-zh)逐项核对重做次数和结果。
- **退出码 5。** 先看提示里的文件名和另存路径。批量取片时，37 至 40 版会保留可疑文件。确认同名文件不对时，如果原片仍在且备用文件名可用，还会另存正确版本。先打开另存的那份。保留原件和 `.h3-films.json`，不要公开。旧文件没有记录、原片也过期时，需要自己验片。确定不对才移走。缺片只重跑 `fetch`，别重交 `submit` 或 `batch`。
- **仍用 36 版？** 同名非空文件会被跳过。每个批次先选空目录，再逐条核实内容。
- **单条下载中断。** 先备份临时文件，在同一目录按[原任务号](../START.zh-CN.md#recover)续取。过期则[找已有副本](#file-zh)。

此前用视频包 37 和两笔已付费原单实测，中文包断线后续取，英文包退出重开后续取，均与原片逐字节相同。整批测试使用受控回包和真实影片，37 版标出了 5 字节占位文件，也识别出同样大小、内容已改的样本。[37 版变化](versions.zh-CN.md#v37)

<a name="tool-status-zh"></a>

### 12 月 23 日 · 重启后结果还能领吗？

[先找本机副本](../examples/minih3/README.md#resume)。按[当前说明](https://minih3.dev/api-docs/zh/tool_job)，2026 年 12 月 23 日 07:23:18（UTC+8）之后提交的异步任务，完成后 24 小时内可用原编号跨重启领取。我们实查两笔升级前已领的旧单，九小时内再查都报 404。已扣款却拿不到结果，先找支持，不要重交。`503 job_lookup_failed` 先等再查原号。`500 job_interrupted` 先[核对原单和用量](workflow.md#recover-tool)。拿到结果及时保存。

这次服务更新也调整了高亮字幕的空格。看[压好字幕的成片](finish.md#captions)，重点核对中英文姓名前后。仓库示例做了重启相关错误的离线测试。字幕样式改动来自服务团队说明。

<a name="analysis-zh"></a>

### 12 月 23 日 · 拉片还没拿到，需要再交一次吗？

**先找原任务。** 同一份[拉片](https://minih3.dev/api-docs/zh/tool_breakdown_v1)还在做，或做好了还没领，重复提交会收到 `409 breakdown_in_progress`，本次重复请求不收费。原来是异步任务时，用 `error.details.job_id` [取回原拉片](workflow.md#resume-analysis)。首次成功领取仍可能按交付内容收费。手里已有任务号就直接查。

**Grok 拉片明确失败。** 如果终态是 `breakdown_failed`，按[官方说明](https://minih3.dev/api-docs/zh/guides/agents#v38)核对本次未扣费。不要重发原请求。先取得同意，再去掉 `"model": "grok"`，为默认分析方式另报一次价。超时、断网或仍在处理时先查原单。

同步调用在返回结果前断线，[这次不收费，结果也取不到](https://minih3.dev/api-docs/zh/guides/remake-flow)。等原调用结束并核对用量。下次获准拉片先看[片源限制](workflow.md#video-limits)，选[异步提交](workflow.md#breakdown)。

拉片查单由服务端更新，已有接口标价不变。要让本机自动查已有回执，可在原私人工作目录加载[新版示例](../examples/minih3/README.md#resume)。

<a name="file-zh"></a>

### 已经完成，为什么没拿到文件？

**先保留任务号。** 用原账号[查原单和实扣](../START.zh-CN.md#recover)。本地没文件，也可能已经生成并扣费。

| 看到的状态 | 下一步 |
| --- | --- |
| `completed` 且没到 `expires_at` | 先在下载目录按任务号找。没找到就[只下载原单](api.md#download)。原片从生成完成起保留 24 小时。 |
| 下载返回 HTTP 409 和 `artifact_not_ready` | 看 `Retry-After`。等完仍早于到期时间，才等待并只重试下载。有效期不明就先查任务。 |
| HTTP 410 或原片已经到期 | 停止重试。原费用照常保留。按下方步骤找副本。 |

**申请过转存？** 在[转存列表](https://minih3.dev/api-docs/zh/exports_list)里按同一个任务号找，拿 `export_id` [查转存状态](https://minih3.dev/api-docs/zh/export_get)，再到自己的存储里打开文件。以前用 `store-v1` 存过的，在[资产列表](https://minih3.dev/api-docs/zh/assets_list)里找到仍有效的副本，再[取新下载链接](https://minih3.dev/api-docs/zh/asset_get)。也检查本机其他项目目录。私有链接别贴进共享日志。实在找不到，再决定是否付费重做。

<a name="batch-zh"></a>

### 批量提交退出码为 4

视频包 34 发现某行缺少 `attempt`、缺少 `accepted` 或 `refused`，或计数与明细对不上，会提示回执有问题。**部分行可能已经扣费。** 保留原清单和所有 `.tasks*.json` 回执。请 AI 智能体用[原批次名](https://minih3.dev/api-docs/zh/create_video_batch)替换省略号，只查 `GET /v1/videos?batch=…`，[翻完所有页](https://minih3.dev/api-docs/zh/list_videos)。逐行核对尝试次数、任务号和实扣。对不上就留作待核，别重交整批。

我们用受控的下载和批量回包复核了中英文正式客户端，没有提交付费任务。[视频包 34 官方说明](https://minih3.dev/api-docs/zh/guides/agents#v34)

<a name="shopping-zh"></a>

### 只有商品链接，还没有商品图

**先查一张[商品卡](https://minih3.dev/api-docs/zh/tool_product_card_v1#from-a-link)。** 看哪款有图，哪款缺价。已有可靠资料和自家授权图，直接[试拍一镜](product-shot.md#中文)，可以省掉这笔查询费。

1. [创建限额密钥](../START.zh-CN.md#account)，只开所需工具的权限，密钥留在本机。[中文电商包搭配一个视频包](../START.zh-CN.md#agent)，让 AI 智能体核对实际加载的版本。这里核的是电商 19、视频 40。版本不同时先[查变化](https://minih3.dev/skill/latest.json)，旧项目升级前先征求同意。
2. [按站点看单价](cost.md#listing-zh)。只取一件商品的公开详情页，移除跟踪参数及个人信息。短链、搜索页、店铺页都不行。商品链接会发给外部数据服务。
3. 把下方要求交给智能体。确认链接可以外发后再提供。自己写代码可直接看[接口调用示例](https://minih3.dev/api-docs/zh/tool_product_card_v1)，两条路选一条。

> 先报查一张商品卡的费用，等我批准再发。批准后只异步请求这张卡，私下留好任务号，查同一笔结果。列出实际市场、币种、读取时间和起订量。逐款告诉我有没有自己的图片、属于哪种价格、缺哪些值。到这里停下，让我挑款。先不搜索、不补查、不下载或上传图片、不出片。

**拿到卡先对市场和币种。** 希望市场不符时就停下，可加 `strict_market: true`。把单买价、拼单价、阶梯价、原价、促销价和运费分开。款式缺价就留空，部分缺价的卡也可能收费。图片链接不代表已获使用权。确认授权，拿到同一款的本地图，再[试拍单图](product-shot.md#中文)或[换进参考片](product-swap.md#中文)。

**少了款式怎么办？** 只有淘宝和速卖通可[另补一次](https://minih3.dev/api-docs/zh/tool_product_variants_v1)。在 24 小时内使用已交付的 `card_id`，带 `async: true`，不用链接或市场参数。淘宝用原卡补查也必须异步。`added` 有新增才收补查费。改传链接可能另买一张卡。遇到 `nothing_more_to_fetch`，让商家逐项核缺口。

**还在选货。** [关键词搜索](https://minih3.dev/api-docs/zh/tool_product_search_v1#then-card)会把关键词发给外部服务。每个有候选的页面单独计费。只有 1688、拼多多、京东、淘宝可翻页，确认费用后再用返回的 `next_cursor` 查下一页。先选一件，再决定是否查卡。[以图找货](https://minih3.dev/api-docs/zh/tool_product_image_search_v1#consent)只支持 1688，最多五条候选。图片会发给外部服务，必须先征得图片主人明确同意。候选与标价仍要核实。

<a name="collect-zh"></a>

#### 请求发出去了，要再发一次吗？

**先留好原编号。** 四种工具都建议带 `"async": true`。HTTP 202 时保存 `pd_` 任务号。用 `GET /v1/tools/jobs/{job_id}` [查同一笔](https://minih3.dev/api-docs/zh/tool_job)，间隔至少 10 秒。`Retry-After` 更长就按它等。第一次拿到应付费的结果时可能扣款，需要有相应扣费权限的密钥。在 24 小时保留期内尽快领取并私下保存，按[用量记录](https://minih3.dev/usage-logs)核对实扣。最多同时占用三个任务名额，完成未领也占用。

[服务重启](#tool-status-zh)后，保留期内仍用原 `pd_` 编号查。

- `no_candidates` 是空页，免费。`job_not_found` 可能是过期，先查历史扣款。
- `unknown tool` 时停下核可用范围。请商家提供确切款式、授权图、能证实的卖点和价格条件，只填能确认的内容。
- 领取时若报 `403 insufficient_user_quota`，说明再次核验额度未通过。如决定补足余额，在保留期内只查原编号，首次成功领取可能扣费。提交时报 403 则先看有没有受理。

- 超时没拿到编号，先追原请求和用量，别自动重发。

我们核对了正式文档、公开价和两个视频包 40 分别搭配电商包 19 的临时目录，还跑了两份首镜估价。尚未逐站验证实际交付。

<a name="retry-zh"></a>

### 提交超时，原单受理了吗？

**用 curl 交过视频，连接断了。** 视频包 40 的提交示例带 `Idempotency-Key`。同一账号、同一份请求、同一个键，24 小时内适用。图片链接也要原样保留。先查原单。旧命令没带键，或者记录丢了，先核任务列表和用量。补一个新键重新提交可能再扣费。

用 `h3.py submit` 时保留原运行目录里的 `.h3-submits.json`。重试前先[找原单](../START.zh-CN.md#recover)。`list --idempotency-key` 填原请求键，切勿填 API 密钥。不要公开进程参数。`unresolved` 先等。`not_found` 也可能是请求键过期。

视频包 33 和 34 遇到记录损坏、首次保存失败，或同一笔记录满 24 小时，会停止。**记录丢失、换目录或使用 `--new` 可能另开付费单。** 按 `--after` 翻完所有页，缺页或缺回执时总额待核。[第 32 和 33 版说明](versions.zh-CN.md#v33)

<a name="country-zh"></a>

### 视频包 31 和电商包 12 · 按国家找参考片

[查看 TikTok 榜单](https://minih3.dev/api-docs/zh/tool_trending)免费。先看拿到的是视频周榜还是标签榜，标签里的例子可能来自别国。[取回一条片](https://minih3.dev/api-docs/zh/tool_fetch_tiktok_v1)需要授权，另算费用。已有参考片就跳过。

<a name="hosted-zh"></a>

### 视频包 30 和电商包 11 · 让 MiniH3 接着复刻，或把成片送到自己的存储

**已有复刻计划**　先让 AI 智能体报价。可以直接说「用我确认过的计划，列出剩下几段、总价以及每段在哪儿等我验片。给我方案后停下。」只有商品图就[先试一镜](product-shot.md#中文)。

1. 用 `remake-v1` 做到 `plan` 返回的 `run`，给定费用上限 `limit_usd`，省略 `confirm`，[只取方案不收费](https://minih3.dev/api-docs/zh/guides/hosted-remake#offer)。`quote.usd` 是剩余段落的预计费用，已经花过的钱另计。只获准试一段时就停在报价处。
2. **挑选验片时机。** 商品、人物或台词不能错就用 `approve_each`，每段都先看。默认 `approve_first` 在首段通过后可以连续做完其余各段。明确选 `auto` 连首段也不会等你看，遇到技术问题还可能自动付费重做一次。[比较三种方式](https://minih3.dev/api-docs/zh/guides/hosted-remake#modes)
3. **同意后才启动。** 确认 `start` 后就可能开始付费生成，每段和重做都计入上限。附带的技术检查不核商品和人脸。私下保存 `hosted_id`，用 `get` 查进度，验过哪条就确认哪条。如果启动后断线，按[托管接口说明](https://minih3.dev/api-docs/zh/tool_remake_hosted_v1)用原请求找回同一次托管，别另开一单。

**只想转存成片**　可以单独[发起转存](https://minih3.dev/api-docs/zh/exports_create)。在本机为每个文件生成专用、限时的上传链接，存储密钥留在本机，链接也要保密。[先送一条](https://minih3.dev/api-docs/zh/guides/own-storage#first)，[查交付状态](https://minih3.dev/api-docs/zh/export_get)，去自己的存储里打开确认后再送整批。回执只写长度一致时，仅代表字节数相同。MiniH3 转存免费，存储服务商可能收请求费和空间费。

[官方第 30 版说明](https://minih3.dev/api-docs/zh/guides/agents#v30) · [谁能看转存记录](https://minih3.dev/api-docs/zh/guides/start-and-billing#read-only-key) · [查实际加载的版本](../START.zh-CN.md#refresh)

本页核对了技能包文件和公开接口说明。未为此页实际启动付费托管或向外部存储传送文件。

### 视频包 29 和电商包 10 · 手上的镜头可以接着做什么

- **本地有参考片**　有权使用的 MP4、MOV 可[私下上传](workflow.md#local)，用 `upload_id` 拉片。快手可先[取有授权的单条](workflow.md#kuaishou)，抓取和拉片分开计费。
- **已有几段好镜头**　[拼接镜头、放入自己的人声和配乐](finish.md#中文)。每步确认片源要求，先领到视频结果，再把编号交给下一步。本地视频的拉片上传编号不能直接拿去剪拼。
- **商品或文字不能错**　两项[可选检查](finish.md#checks)各自计费。即使没有标出问题，也要亲自对片。
- **想核账**　[查任务](api.md#lookup)时能看到有记录的计费档位和秒数。[只读密钥](https://minih3.dev/api-docs/zh/guides/start-and-billing#read-only-key)能看全账号的素材和用量，不能上传、调用工具或领取工具结果。

**核对范围**　中英文视频包均已安装验证，另核了客户端只读估价和已有视频任务的计费字段。剪辑、抓取和商品文字检查按正式文档整理，本指南尚未付费跑完整后期流程。

[官方第 29 版变动](https://minih3.dev/api-docs/zh/guides/agents#v29) · [从一批镜头到一条成片](https://minih3.dev/api-docs/zh/guides/product-line) · [按场景开始](../catalog/scenes.md#中文)

### 新项目先查版本

视频包第 27 版及以下、电商包第 8 版及以下，需要[先手动更新一次](../START.zh-CN.md#refresh)。从[视频包 28 和电商包 9](https://minih3.dev/api-docs/zh/guides/agents#v28)开始，AI 智能体在每次会话首次使用技能前检查新版，经你同意才更新，并在本地保留旧包。也可用[免密钥版本清单](https://minih3.dev/skill/latest.json)核对实际使用的 `VERSION`。此次更新没有改变 API 单价。手里有进行中的任务，保留原编号[查状态或取片](../START.zh-CN.md#recover)，升级技能包无需重做视频。

<a name="features-zh"></a>

### 视频包 27、电商包 8 · 哪一步有变化？

- **先处理旧音频。** 2026 年 12 月 20 日以前上传的 MP3 或 M4A 可能保存不完整，请从原文件重新上传。WAV 和图片不受影响。每个账号的上传总量上限现为 2 GB。
- **只有本地商品图。** [单图直传 API 示例](api.md#中文)可以随视频请求提交一张图。[480p 终端示例](../START.zh-CN.md#terminal)仍可直接填本地路径，脚本代办上传。接第三方客户端先[核对设置](https://minih3.dev/api-docs/zh/guides/openai-tools#settings)。
- **改编超时。** 直接用改编编号[找回最新版](workflow.md#recover-zh)。旧记录号只会取回对应版本。核对实际改动后再出片。
- **复刻多段。** [先看并接受第一段](remake.md#episode-zh)，余下逐段按顺序提交。接拍同一镜头时先验收前段并取尾帧。长段可能拆开，每拆一次最多多计 1 秒，已含在新报价里。近景和特写仍要对照原片。
- **保留环境声、去掉配乐。** [选择声音要求](product-shot.md#sound-zh)后听一遍提示的时间段。可选付费质检可能听错，电商包也补充了这一步的验收方法。

上述功能依据[视频包第 27 版说明](https://minih3.dev/api-docs/zh/guides/agents#v27)整理。接口支持一种请求格式，仍需逐个验证第三方应用。核对日之后的变化见[官方最新说明](https://minih3.dev/api-docs/zh/guides/agents#changelog)。
