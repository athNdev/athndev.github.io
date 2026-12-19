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

The University of Newcastle moved from Blackboard to Canvas ahead of Semester 1, 2022. Saving a course by hand meant opening its folders, downloading individual attachments and rebuilding their hierarchy on disk. I wrote BBResque so students could save the course materials they already had access to in one go.

## Downloading a course

The Windows command-line utility opened a Chrome session in which the student signed in and selected a course-materials page. When the student confirmed the page was ready, BBResque followed the course folders and attachment pages and saved the files under Downloads in matching folders.

![BBResque workflow diagram from a selected Blackboard course page through folder traversal and attachment discovery to a local Downloads tree.](/assets/portfolio/bbresque-workflow.webp "The student selects the course, then the tool follows its folders. Week 1 is a fictional folder name.")

## Browser automation and releases

Puppeteer handled navigation inside the student’s signed-in Chrome session. Cheerio parsed the course pages to find folder and attachment links. Folder discovery could recurse into another level of the course tree, and separate browser tabs could handle those discoveries concurrently. The download code streamed file bodies to disk, created folders as needed and reported each file in the terminal. The scope was the selected course-materials page and the folder tree reachable from it. [Folder crawler](https://github.com/athNdev/BBResque/blob/main/folder_pages_crawler.js) · [Download writer](https://github.com/athNdev/BBResque/blob/main/downloadFile.js)

I packaged the tool as an npm command for Windows. Later releases improved folder organisation and fixed failures from special characters and incorrectly encoded paths. The GitHub repository is archived. The MIT-licensed source and package remain available, with 1.5.5 as the last npm release. [Package manifest](https://github.com/athNdev/BBResque/blob/main/package.json)

[Archived source and version history](https://github.com/athNdev/BBResque) · [npm package](https://www.npmjs.com/package/bbresque)
