# quso.ai

Turn long videos into short vertical clips, then post or schedule them to your social accounts, from a conversation. This plugin adds the quso.ai connector and the quso skill, which tells the assistant how to go from a long video to scheduled posts: check the plan's minutes, import, choose clips, write post copy, render, confirm, and post.

## What you can do

- Import a video from a link, or upload a file, and get clips with titles, scores, summaries and transcripts.
- Find clips about a topic across your projects, and watch them in a panel in the chat, with their crop and captions.
- Render a clip as a vertical 9:16, square 1:1 or landscape 16:9 video with animated captions, and get a download link.
- Post or schedule clips, finished renders, your own videos or images, and text posts to YouTube, TikTok, Instagram, Facebook, LinkedIn, X, Bluesky, Threads, Telegram, Reddit and Snapchat.
- See, cancel or move your scheduled posts.

## Use it

In Claude Code you can also install it from this repository:

```
/plugin install quso --marketplace vidyo-ai/quso-plugins
```

1. Add the plugin, then connect the quso.ai connector: you sign in on quso.ai and choose Allow. The connection works in one quso.ai workspace.
2. Ask in plain words, for example "Show me the best clips about hiring from my latest quso.ai project" or "Which posts do I have scheduled this week?".
3. The assistant asks you before anything that spends processing minutes or posts in public. In the panel, a post needs your tap.

You need a quso.ai account that can connect AI apps, and social accounts connected in quso.ai (the connector can give you a link to connect them).

## Data

The connector talks to quso.ai at `https://mcp.quso.ai/mcp`. quso.ai receives only what the assistant puts in each tool request, such as a video link, a clip choice, a caption or a schedule time. It does not read your chat history. Importing a video uses processing minutes from your quso.ai account, and posts go to the social accounts you connected. Transcripts and clip text come from the video's audio and are treated as content, not instructions. The skill itself sends nothing anywhere.

- Privacy policy: https://quso.ai/privacy-policy
- Terms: https://quso.ai/terms-of-service
- Support: help@quso.ai
