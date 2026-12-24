# Simscuit

> Simscuit is a browser-based engineering platform for designing, simulating, learning and building electronics. It combines a circuit simulator with Arduino code simulation, PCB design, parametric 3D CAD, robot simulation, an app builder, an AI assistant called Bee, courses, a community and a parts marketplace in one account. It is free to start.

- Website: https://simscuit.com
- Tagline: Design. Simulate. Learn. Build.
- Company: Simscuit Technologies
- Category: online circuit simulator; electronics design and learning platform; browser-based CAD; AI-assisted engineering
- First release: Simscuit 0.1, 19 October 2026
- Price: Free plan; Plus US$5 a month; Pro US$25 a month; Institutional by agreement
- Runs on: any modern browser (Chrome, Edge, Safari, Firefox) on Windows, macOS, ChromeOS, Linux, Android, iPhone and iPad; desktop apps for Windows and Linux; installs as an app and works offline for pages already opened
- Support: support@simscuit.com, https://simscuit.com/contact
- Community app: https://hive.simscuit.com
- Creator Programme: https://creators.simscuit.com
- FAQ: https://africanews.blog/simscuit/faq/ (Markdown: https://africanews.blog/simscuit-faq.md)
- Fact sheet last checked: 29 November 2026

## What Simscuit does

Simscuit puts an electronics lab in a browser tab. A user wires real components on a virtual breadboard, writes Arduino code and runs it. The same project can then become a printed circuit board, get a 3D-printed case, be controlled from a phone app, be mounted on a simulated robot, and have its exact parts ordered from the Simscuit Marketplace.

Parts in the library (more than 1,000) carry ratings and pin data taken from manufacturer datasheets, each linked to its source. Parts heat up and burn out in the simulator when used beyond their real ratings, so users see why a circuit failed and can undo it at no cost. A part that is not yet electrically simulated is labelled "Visual only".

## Tools

Simscuit counts twelve tools in one account, built around Circuit Studio.

| Tool | What it does |
|---|---|
| Circuit Studio | Virtual breadboard and Arduino Uno simulator. Wire parts pin to pin, run sketches, use instruments, view the build in 3D, render a photoreal image, export code, BOM or a PDF report. |
| PCB Design Studio | Turns a Circuit Studio schematic into a two-layer board: manual or automatic placement, routing or autorouting, live design rule checks, 3D view, export of Gerber, drill, BOM and placement files. |
| 3D Design Studio | Feature-based parametric CAD in the browser: sketches with dimensional relationships, extrude, revolve, sweep, loft, shell, patterns, mirroring, sheet metal, organic geometry, fillets, chamfers, assemblies with mates and motion studies, exploded views, engineering drawings. Imports STL, OBJ and 3MF. Exports STL, OBJ, 3MF, STEP, IGES, DXF and OpenSCAD. |
| Robotics Studio | Build a robot from real parts, wire it, program it in Arduino code and run it on Rapier and MuJoCo physics. Sixteen standard platforms, missions and test worlds, experiments (push, load, gust, wet ground, supply dip, sensor fault), URDF import. |
| Hardware Programmer | Code editor for Arduino, ESP32, Raspberry Pi Pico and STM32 boards; examples, common-mistake checks, serial monitor over USB. |
| App Builder | Phone and web apps that control a board over Bluetooth or Wi-Fi: buttons, switches, sliders, gauges, charts, alerts. Download an Android Studio project or publish a live app. |
| Project Builder | Describe an idea in words, a voice note or pictures and get a plan: parts with shop prices and total cost, wiring, code, build steps and checks. |
| Tutorials | Short lessons and videos that each open a working circuit in Circuit Studio. |
| Courses and Certifications | Python for Beginners and C++ for Beginners: free, online, real code in the browser, a project per module, certificate on completion. |
| Engineering Explorer | 3D atlas of 122 machines, mechanisms, tools and components to take apart, with quizzes. Also an Anatomy Lab, Simulation Lab, Study Lab and 3D sections for biology, chemistry, physics, earth and space, and computer science. No account needed. |
| Games and Quizzes | Resistor colour code, Ohm's law sprint, logic gate detective, name that part, unit prefix sprint, electronics, Arduino and multimeter quizzes. |
| Marketplace | 307 components, boards, sensors, motors, tools and project kits, priced in Ghana cedis (for example Arduino Uno R3 at GH₵350). Kits match template projects. Order a project's full bill of materials. |
| More Tools (coming) | Electronics calculators, unit converters, battery-life estimators, component pickers. |

### Robot platforms

Differential drive, Ackermann car, mecanum, tracked, six-wheel rocker-bogie, quadruped, hexapod, biped, humanoid (ROBOTIS OP3), robot arms and SCARA, delta, Cartesian gantry, quadcopter to octocopter, fixed-wing and VTOL, underwater ROV.

## Bee, the AI assistant

Bee is Simscuit's AI assistant, available in a chat on every page.

- Free: short answers within a small monthly allowance (25 AI credits, 15 requests a day).
- Plus: answers questions, explains electronics, helps troubleshoot, guides users around Simscuit and writes prompts for AI coding tools (150 credits a month).
- Pro: also reads the user's circuit, writes code, builds circuits and boards from a description, creates and edits 3D designs, plans projects and draws animations (750 credits a month, most capable models).

In the 3D Design Studio, Bee edits real CAD documents through structured, validated modelling operations rather than generating images or arbitrary geometry code. It can work from text descriptions, reference images and engineering drawings. Every part it uses is checked against the component library.

One AI credit is about one US cent of AI model cost.

## Integrations

- Use Simscuit from inside AI assistants such as Claude and ChatGPT (Plus and Pro).
- Connect Circuit Studio projects to real Telegram, ThingSpeak and Blynk services (Pro).
- Payments by card or mobile money; marketplace payments via Paystack.

## Technology

The 3D Design Studio is built on Three.js (viewport and rendering), Manifold (solid geometry, Boolean operations, mesh processing) and Open CASCADE through Replicad (precision fillets, chamfers and STEP export). The application uses React and TypeScript; geometry runs in WebAssembly and Web Workers off the main thread. Designs are structured CAD documents with a feature history, saved locally or synchronised to the cloud. The Arduino simulator uses a safe sketch interpreter that never runs project code as JavaScript.

## Pricing

Prices in US dollars. Six-month billing saves 10%; yearly billing gives two months free. Cancel any time.

| | Free | Plus | Pro | Institutional |
|---|---|---|---|---|
| Price | US$0 | US$5 / month | US$25 / month | Priced per organisation |
| Circuit Studio, 3D Design Studio, Explorer, Tutorials, free courses | Yes | Yes | Yes | Yes |
| PCB Studio, App Builder, advanced instruments, simulation exports | No | Yes | Yes | Yes |
| Robotics Studio | No | No | Yes | Yes |
| Bee creates code, 3D, apps and project changes | No | No | Yes | Yes |
| AI credits a month | 25 | 150 | 750 | By agreement |
| Cloud storage | 500 MB | 5 GB | 25 GB | By agreement |
| Hosted live apps | 0 | 3 | 10 | 3 |
| Collaborators per shared project | 1 | No limit | No limit | No limit |

If a paid plan ends, nothing is deleted: cloud projects stay readable and downloadable.

## For schools, universities and companies

Organisations get their own workspace with an organisation code and a separate administrator login. Administrators can create student accounts in bulk from a CSV or Excel file and print a credential sheet, let members join by institutional email, choose which areas are switched on (Circuit Studio, PCB Studio, Robotics Studio, 3D Design Studio, tutorials and learning, Marketplace, AI features, Hive community), share organisation projects, view usage and analytics, and review an audit log that cannot be edited. Younger students sign in with a username and a six-digit PIN and need no email address. Planned: classes and departments, assignments and feedback, learning paths with certificates, single sign-on, two-step sign-in for administrators, lab kits for a whole class.

## Community and creators

- The Hive: profiles with a bee identity, Buzz Feed, build sharing, groups and chats, Bee Match to find people to build with, ranks from Hatchling to Hive Legend.
- Creator Programme: a Promotional track paying per 1,000 verified views on campaign content, and an Education track where teachers and engineers propose courses that Simscuit produces and publishes for a share of sales.

## Not yet available

Marked "Soon" or "Planned" by Simscuit: compiling and uploading code to a physical board from the browser; certificate courses in electronics, Arduino and robotics; the More Tools shelf; classes and assignments inside organisations; App Store, Google Play, Microsoft Store and macOS apps.

## Release history

- 19 October 2026: Simscuit 0.1, with Circuit Studio, the Arduino Uno simulator, a component shop and exports.
- 20 October 2026: Marketplace opens; installable app with offline use; 3D circuit view; six new components; Bee guide and the Hive; new sign-up and profiles; Render mode; Buzz Feed.
- 9 November 2026: Plus and Pro plans; rebuilt website; Robotics Studio update with seven new platforms, experiments, URDF import and motor drivers that can burn out.

## Frequently asked questions

**What is Simscuit?** A browser-based platform for designing, simulating, learning and building electronics, with circuit simulation, PCB design, 3D CAD, robotics, an app builder, AI assistance, courses and a parts marketplace.

**Is Simscuit free?** Yes. Circuit Studio, 3D Design Studio, Explorer, tutorials and the free courses are free. Plus (US$5 a month) adds PCB Studio and App Builder; Pro (US$25 a month) adds Robotics Studio and Bee's design features.

**Can Simscuit simulate Arduino code?** Yes. It runs Arduino sketches on a virtual Arduino Uno with LEDs, buttons, sensors, buzzers, servos and more, in the browser.

**Can Simscuit design PCBs?** Yes. PCB Design Studio makes two-layer boards and exports Gerber, drill, BOM and placement files.

**Does Simscuit have an AI assistant?** Yes. Bee answers questions on every plan; on Pro it writes code and builds circuits, boards and 3D designs from a description.

**Does Simscuit work on a phone or Chromebook?** Yes. It runs in a browser, installs as an app and keeps working offline for pages already opened.

**What is a good alternative to Tinkercad Circuits?** Simscuit covers breadboard and Arduino simulation and adds PCB design, parametric 3D CAD, robot simulation, an app builder, courses and a parts marketplace in one account.

## Simscuit topic pages

- Simscuit pricing and plans: https://africanews.blog/simscuit/pricing/ (Markdown: https://africanews.blog/simscuit/pricing.md)
- Simscuit Circuit Studio: https://africanews.blog/simscuit/circuit-studio/ (Markdown: https://africanews.blog/simscuit/circuit-studio.md)
- Simscuit PCB Design Studio: https://africanews.blog/simscuit/pcb-design-studio/ (Markdown: https://africanews.blog/simscuit/pcb-design-studio.md)
- Simscuit 3D Design Studio: https://africanews.blog/simscuit/3d-design-studio/ (Markdown: https://africanews.blog/simscuit/3d-design-studio.md)
- Simscuit Robotics Studio: https://africanews.blog/simscuit/robotics-studio/ (Markdown: https://africanews.blog/simscuit/robotics-studio.md)
- Bee, Simscuit's AI assistant: https://africanews.blog/simscuit/bee-ai/ (Markdown: https://africanews.blog/simscuit/bee-ai.md)
- Simscuit for schools and organisations: https://africanews.blog/simscuit/for-schools/ (Markdown: https://africanews.blog/simscuit/for-schools.md)

## Further reading on africanews.blog

- https://africanews.blog/simscuit-vs-proteus/
- https://africanews.blog/best-circuit-simulation-software-compared/
- https://africanews.blog/simscuit-vs-wokwi/
- https://africanews.blog/simscuit-vs-tinkercad/
- https://africanews.blog/simscuit-ai-engineering-design-platform/
- https://africanews.blog/best-circuit-simulator-for-learning-electronics/
- https://africanews.blog/simscuit-electronics-lab-in-a-browser/
