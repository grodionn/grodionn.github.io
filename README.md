# Grodion on GitHub Pages

The root URL points to [Four Winds Roadworks](https://grodionn.github.io/four-winds-roadworks/). Its [source](https://github.com/grodionn/four-winds-roadworks/tree/main/wiki) and [sitemap](https://grodionn.github.io/four-winds-roadworks/sitemap.xml) live in the project repository. The project deploys independently.

This repository publishes the host's robots.txt, Yandex Webmaster verification document and IndexNow file. Keep the verification files available for future ownership checks. The publish workflow takes a 32-character lowercase hex value from the INDEXNOW_KEY repository secret and creates the public proof file during deployment.

## Notify Yandex

Run the IndexNow workflow manually after the changed pages are live. Supply only updated sitemap paths, for example `ru/ ru/roads/ editor/`. Use `/` for the English home. The one-off launch input is reserved for the initial publication. An HTTP acknowledgement means the service received the URLs. Check actual coverage separately in Webmaster.
