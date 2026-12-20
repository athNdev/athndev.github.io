+++
title = "BBResque"
description = "Node.js CLI that mirrors a Blackboard course’s file tree."
stack = "Node.js"
order = 5
repository = "https://github.com/athNdev/BBResque"
language = "JavaScript"

[diagrams."bbresque-workflow.webp"]
title = "From course page to Downloads"
steps = [
  { title = "Select a course", description = "Sign in to Blackboard in Chrome and open a course-materials page." },
  { title = "Find attachments", description = "Puppeteer follows course folders. Cheerio reads attachment pages to find the file links." },
  { title = "Rebuild the course tree", description = "Write the files under Downloads in folders that match the course. For example, a handout in Week 1 stays in Week 1." },
]
+++

I built BBResque when the University of Newcastle moved from Blackboard to Canvas before Semester 1, 2022. It saved the available materials from a selected Blackboard course in one run and preserved its folder structure.

## Downloading a course

The Windows CLI opened Chrome for the student to sign in and select a course-materials page. On confirmation, BBResque copied the reachable attachments into matching folders under Downloads.

![BBResque workflow diagram from a selected Blackboard course page through folder traversal and attachment discovery to a local Downloads tree.](/assets/portfolio/bbresque-workflow.webp "The student selects the course, then the tool follows its folders. Week 1 is a fictional folder name.")

## Browser automation and releases

Puppeteer navigated the signed-in Chrome session. Cheerio parsed pages for folder and attachment links. Discovery recursed through nested folders and could run across multiple tabs. The download writer streamed each file to disk, created folders as needed and reported progress in the terminal. [Folder crawler](https://github.com/athNdev/BBResque/blob/main/folder_pages_crawler.js) · [Download writer](https://github.com/athNdev/BBResque/blob/main/downloadFile.js)

I packaged the tool as an npm command for Windows. Releases improved folder organisation and fixed special-character and path-encoding failures. The GitHub repository is archived. The MIT-licensed source and final npm release, 1.5.5, remain available. [Package manifest](https://github.com/athNdev/BBResque/blob/main/package.json)

[Archived source and version history](https://github.com/athNdev/BBResque) · [npm package](https://www.npmjs.com/package/bbresque)
