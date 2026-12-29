# pornboxd for Stash

This adds [pornboxd](https://pornboxd.com) to [Stash](https://github.com/stashapp/stash). pornboxd is a catalog of VR porn with about 92,000 videos from more than 800 studios, including JAV VR.

With it, Stash can:

- search pornboxd by title, by JAV code (such as `KAVR-510`) or by the name of your file
- fill in the title, date, studio, performers, tags, description and cover of a video
- fill in the details and the photo of a performer
- do the same from a pornboxd link that you paste

It is free, and you don't need an account.

[Our page about this Stash scraper](https://pornboxd.com/tools/stash-app-vr-scraper) has the install steps with copy buttons, answers to questions and the list of what we want to add next.

## Install

1. In Stash, open **Settings**, then **Metadata Providers**.
2. Under **Available Scrapers**, click **Add source**.
3. Fill in these three fields and save:
   - Name: `Tulpar`
   - Source URL: `https://raw.githubusercontent.com/tulpar-media/stash-addons/main/scrapers/index.yml`
   - Local path: `tulpar`
4. Open the new source, select **pornboxd** and click **Install**.

To use it, open a video, go to **Edit**, click the search button next to **Scrape with...** and choose **pornboxd**.

## What is sent to us

Stash puts the name of your file in the search box. When you press search, that text is sent to pornboxd.com, so change it first if you don't want to send it. We don't save these searches in our database. Like most websites, our server keeps a normal log of the requests it gets.

## Something is wrong or missing?

Open an issue here and we will fix it.

## License

[MIT](LICENSE). The license covers the code in this repository, not the pornboxd name or the content of pornboxd.com.

Made by Tulpar Digital Media, the company behind pornboxd.
