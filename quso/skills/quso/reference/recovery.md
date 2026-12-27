# When a quso.ai call fails

A refused call returns `<code>: <message>`. The message is written for the person: pass on what it says in plain words, then do what the table says. Never retry a call that spends minutes or posts unless the table says it is safe.

| Code | What it means | What to do |
| --- | --- | --- |
| `invalid_argument` | An argument is wrong or out of range: a time too soon, a caption too long, a missing Reddit title. | Fix the argument the message names. If the call spends minutes or posts, show the person what changed and wait for a clear yes before you call again; otherwise call again. |
| `not_found` | The id does not exist in this workspace. | Check the workspace with `whoami`. Find the right id with `list_projects`, `search_clips`, `list_renders` or `list_posts`. |
| `unsupported_platform` | `import_media` cannot import from that site. | Ask for a link from a supported site, or for the file itself (`pick_file`, or `create_upload` in an app with a shell). |
| `media_unavailable` | The video is private, removed, live, or cannot be read. For a file attached to the chat, the chat app would not hand it over: its link may have expired. | Ask for a public link or the file. For an attached file, ask the person to attach it again, then call again. |
| `limit_reached` | The account has no credits left, or fewer than the video takes (1 credit is 1 minute of video). | Say that the account needs credits, with the numbers from the message. If the message says the free plan can be topped up with credits, say that and give its link. Do not retry. A shorter video still fits if it is within `max_importable_seconds`. |
| `locked` | The person's plan does not include this action, for example posting their own media. | Say what the plan does include (the message says), and offer the way that works, such as `publish_clip` for a quso.ai clip. |
| `rate_limited` | Too many calls of this kind in a short time. The message names the limit and gives `retry_after` in seconds and the time it lifts. `get_usage` lists every limit with what is left. | Stop starting new work of that kind. Carry on with work already started, and resume after `retry_after`. |
| `upload_incomplete` | The file did not arrive whole, or cannot be read as video or audio. | If the PUT failed or was cut off, PUT the file again to the same URL while it is valid, then call `complete_upload` or `publish_media` again. If the whole file arrived and is still refused, it is not a readable video or audio file: ask for another. |
| `upload_expired` | The upload URL expired (1 hour for `create_upload`, 15 minutes for `create_media_upload`). | Start a new upload. |
| `try_again` | A passing problem; nothing changed. | Repeat the same call once after a few seconds. `import_media` with the same `idempotency_key` cannot import twice. For `cancel_post` and `reschedule_post`, the message says the post's current state: the post was not lost. |
| `not_connected` | The social set, or the platform, is not connected on this plan. | Call `connect_social_accounts` (for one platform, pass `platform`) and give the link only to the person; it posts and spends nothing. For X, ask first: connecting X here replaces an own-key X setup, if they have one. Call `list_social_accounts` again after they say they are done. |
| `already_posted` | On a plan with scheduling, the clip already went out, is booked, or is going out on a target platform of this social set; or a post of it there may have gone out (its outcome is unknown). Nothing was posted. The message names each post, with its time and link. A Story counts only against a Story, and only for its day. | Tell the person where it already went out. Post only to the platforms where it has not, by leaving the others out of `targets`, or choose another clip. Pass `repost: true` only when the person asks to post it there again, for example because the platform took the post down. |
| `template_not_supported` | The look of the workspace's default template for the video's format (9:16 unless you asked for another) cannot be used for this clip: for example, no clip was exported with it in quso.ai yet, it changed since its last export, or this clip's layout cannot match it. `publish_clip` does not post quso.ai's stock look in its place. Nothing was posted. | Pass on why, then offer the ways on that the message gives. When it says so: the person exports one clip with that template in quso.ai, look unchanged, and you call `publish_clip` again. Or the person exports this clip in the editor and you post it with `list_renders` and `publish_render`. Or, if they want the stock look, `render_clip`, show it, then `publish_render`. On a plan without `publish_render`, they post the clip from quso.ai. |

## A batch call with refused items

`import_media_batch`, `get_projects`, `render_clips` and `get_renders` answer normally even when some items are refused. A refused item has `ok: false` and an `error` with a `code` and a `message`: handle it by the table above.

- When the table says to call again, send only the refused items. The others are already done.
- `try_again` on an item whose message says it was interrupted: that item may have been done. Look for it with `list_projects` (an import) or `list_renders` (a render) before you ask for it again.
- The whole `import_media_batch` call got no answer: the same links with the same `idempotency_key` each cannot import twice. Without keys, check `list_projects` first.

## A project that ends badly

- Stage `failed`: `get_project` gives the error text. Tell the person; a new import of a different link or file is the only fix.
- Stage `locked`: the project is locked on this plan. It opens in quso.ai.

## A post that fails

`get_post` says at which stage a post failed and why:

- `render`: the clip could not be rendered. Try `render_clip` to see the reason, or choose another clip.
- `validation`: the platform's rules refused it, for example a caption or video too long for that platform. Fix it, show the person what changed and wait for a clear yes, then post again; this makes a new post.
- `post`: the platform refused or did not answer. Check the account is still connected (`list_social_accounts`); if it is, ask the person whether to post again, and post again only on a clear yes.

## A connection that does not work

- The sign-in page says connecting is invite-only: the person's account cannot connect yet.
- The tools are missing in a conversation: the connector may be off for this conversation, or not added. In ChatGPT, the person picks quso with `@quso` in each message that needs it.
