# My YouTube Agent — phone-friendly starter

This project adapts the uploaded `youtube-agent-skill` toolkit into a beginner-friendly,
approval-first content workflow.

## What came from the original ZIP

The original project includes 11 YouTube skills:
- `yt-script`: scripts and hooks
- `yt-package`: title + thumbnail pairing
- `yt-edit`: transcript editing suggestions
- `yt-comment`: comment reply drafts
- `yt-plan`: content planning
- `yt-viral`: niche research from collected public listings
- `yt-retention`: retention analysis
- `yt-shorts`: Shorts ideas from long-video transcripts
- `yt-seo`: descriptions and search-facing text
- `yt-chapters`: chapter generation
- `yt-audit`: channel audit guidance

It also includes six dependency-free Python tools. They are preserved under `skills/`.

The original README explicitly says that the toolkit does not publish videos. It generates material
for the creator to review and upload.

## What this new starter adds

`app.py` is a mobile-friendly Streamlit dashboard that:
1. Collects your channel niche and today's video idea.
2. Creates a detailed prompt you can copy into ChatGPT or another AI assistant.
3. Lets you paste the generated title, script and description.
4. Saves the content in a local JSON review queue.
5. Requires an explicit approval click before marking a draft approved for manual upload.
6. Lets you open YouTube Studio and export your queue.

## Important limitations

- It does not generate AI text by itself; it prepares a prompt for a free AI chat service.
- It does not render video, create thumbnails, upload or schedule videos.
- Approval means you approved a draft for manual upload. It does not authorize automatic publishing.
- A Streamlit app needs to be run on a hosting service. Streamlit Community Cloud can be used for a
  small free hosted demo, subject to its account and usage terms.
- Local JSON storage is suitable for a starter/demo, not reliable multi-device production storage.
- Do not put Google passwords, YouTube cookies, OAuth secrets or API keys in this app.

## Run locally (computer)

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Use from Android

The easiest phone-only route is:
1. Create/sign in to a GitHub account.
2. Create a private repository and upload the project files.
3. Deploy the repository using Streamlit Community Cloud (if available to your account).
4. Open the resulting app URL in Chrome on Android.
5. Use the prompt in ChatGPT, paste the resulting draft back into the app.
6. Review it and use the approval button.
7. Upload manually through YouTube Studio.

Mobile data usage depends on the hosting and AI chat services you use.

## Next development stage

To implement real scheduled publishing, a separate integration is needed:
- Google Cloud project and YouTube Data API v3 enabled
- OAuth consent and secure OAuth token storage
- video file storage/rendering
- upload via `videos.insert`
- explicit approval gate immediately before upload or scheduled publish
- quota handling, upload retry and audit log

Never make the daily scheduler bypass the approval gate. The safe design is: generate -> review ->
approve -> upload/schedule. The YouTube Data API and Google authorization requirements must be
configured before upload code is enabled.

## License

The original included skill files retain their MIT license and copyright notice. The added starter
dashboard is provided under MIT terms in the project root LICENSE.
