# Platform details for quso.ai posts

Numbers change by plan and platform, so read them from `list_social_accounts` (`caption_max_chars`, `title_max_chars`, `thread_caption_max_chars`, `video_limits`, `image_limits`, `image_formats`, `text_only_platforms`) instead of remembering them. Every target is `{platform, caption, ...options}`; an option left out takes the web composer's default.

## What each platform takes

The person posts their own videos and images from their social media page on quso.ai; you post clips, finished renders and text.

| Platform | Clip or own video | Own images | Text only | Options |
| --- | --- | --- | --- | --- |
| YouTube | Yes | No | No | `title` (defaults to the clip's), `made_for_kids`. The caption is the video description. |
| TikTok | Yes | Yes, as a photo post | No | `allow_comments`, `allow_duet`, `allow_stitch`. Photo posts: `cover_image_index`, `photo_title`, `add_music`. |
| Instagram | Yes | Yes | No | `share_to_feed` for Reels. `story` for a Story. `auto_resize` pads an image outside Instagram's ratio to a square (otherwise it is refused). |
| Facebook | Yes | Yes | Yes | `story` for a Story. |
| LinkedIn | Yes | Yes | Yes | |
| X | Yes | Yes | Yes | `thread`, `thread_number`. |
| Threads | Yes | Yes | Yes | `thread`, `thread_number`. |
| Bluesky | Yes | Yes | Yes | |
| Telegram | Yes | Yes | Yes | |
| Reddit | No | Yes, from quso.ai | Yes, through `publish_text` | `subreddit` and `title` are required. |
| Snapchat | Yes | Yes | No | |

`list_social_accounts` is the source of truth for the person's plan: a plan that cannot post its own media or text lists no `image_limits` or `text_only_platforms`.

## Copy that works per platform

- **YouTube:** the title carries the search intent (what the viewer will learn or feel), within `title_max_chars`. The description can be longer: a summary in the person's words, keywords, a call to action and a few hashtags.
- **TikTok and Instagram:** a short first line that restates the hook, then context, then 3 to 5 relevant hashtags. The first line shows before "more".
- **LinkedIn:** a fuller post: a strong first line, 2 to 4 short paragraphs, a question or call to action, hashtags at the end.
- **X and Bluesky:** one sharp line; let the video carry the rest. For a longer idea on X or Threads, turn `thread` on: a blank line starts each new post, and the video goes on the first. Keep each part within `thread_caption_max_chars`.
- **Reddit:** write for the community, not for promotion: a descriptive title and a post that adds value. Check the subreddit's rules with the person; many ban self-promotion.
- **Stories (Instagram, Facebook):** no caption is shown, so leave `caption` out. One image, or one short video (the tool refuses a longer one before anything is posted).

## Free and TikTok-only plans

On a plan whose `route` is `tiktok_direct`, posts go to TikTok only and straight away. On the free plan, the video carries the quso.ai watermark and the caption gets a "made with quso.ai" line. Tell the person before they post.
