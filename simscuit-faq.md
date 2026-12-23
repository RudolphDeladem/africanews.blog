# Simscuit FAQ

> Answers to the most common questions about Simscuit, the browser-based platform for designing, simulating, learning and building electronics. Facts are taken from simscuit.com and the africanews.blog Simscuit fact sheet, last checked 23 December 2026. Website: https://simscuit.com

## About Simscuit

### What is Simscuit?
Simscuit is a browser-based engineering platform for designing, simulating, learning and building electronics. It combines a circuit simulator with Arduino code simulation, PCB design, parametric 3D CAD, robot simulation, an app builder, an AI assistant called Bee, courses, a community and a parts marketplace in one account.

### Who is Simscuit for?
Students, teachers and schools, makers and hobbyists, hardware startups, and engineers who want to check an idea quickly. It is built for people learning engineering by doing, from a first blinking LED to a finished product.

### When was Simscuit launched?
The first version, Simscuit 0.1, was released on 19 October 2026. Paid plans and a major robotics update followed on 9 November 2026.

### What tools does Simscuit include?
Simscuit counts twelve tools in one account, built around Circuit Studio: PCB Design Studio, 3D Design Studio, Robotics Studio, Hardware Programmer, App Builder, Project Builder, Tutorials, Courses and Certifications, Engineering Explorer, Games and Quizzes, the Marketplace, and More Tools (coming).

### What is Simscuit's tagline?
"Design. Simulate. Learn. Build."

### How do I contact Simscuit?
Email support@simscuit.com or use the form at https://simscuit.com/contact. No account is needed to send a message.

## Price and plans

### Is Simscuit free?
Yes. Circuit Studio, 3D Design Studio, Explorer, tutorials and the free Python and C++ courses are free.

### How much do Simscuit's paid plans cost?
Plus costs US$5 a month and Pro costs US$25 a month. Six-month billing saves 10%, and yearly billing gives two months free. Schools and teams get Institutional pricing by agreement.

### What does Simscuit Plus add?
PCB Design Studio, App Builder, advanced instruments and live faults in Circuit Studio, simulations exported as web pages, Bee answers and guidance, 150 AI credits a month, 5 GB of cloud storage and three live apps.

### What does Simscuit Pro add?
Everything in Plus, plus Robotics Studio, Bee that builds circuits, code, 3D designs and project changes, the most capable AI models, AI circuit animations, photoreal product images, 750 AI credits a month, 25 GB of cloud storage and ten live apps.

### How can I pay for Simscuit?
By card or by mobile money, in Ghana cedis. A plan starts once the payment is confirmed.

### What are Simscuit AI credits?
One credit is about one US cent of AI model cost. A typical question to a standard model uses one or two credits. Free accounts get 25 credits a month, Plus 150 and Pro 750. Credits reset each month.

### What happens to my projects if my paid plan ends?
Nothing is deleted. Projects on your device stay yours, and cloud projects stay readable and downloadable. If you are over the free storage limit, saving to the cloud pauses until you free space or subscribe again.

## Devices and access

### Does Simscuit run in a browser?
Yes. It runs in Chrome, Edge, Safari and Firefox with nothing to install.

### Does Simscuit work on a phone, Chromebook or Mac?
Yes. Simscuit runs on Windows, macOS, ChromeOS, Linux, Android, iPhone and iPad.

### Does Simscuit work offline?
Installed versions keep opening pages you have already used when the connection drops, and say so when something needs the internet.

### Is there a Simscuit desktop app?
Yes, for Windows and Linux (AppImage and .deb). It can also be installed from Chrome or Edge on any computer. macOS, Microsoft Store, App Store and Google Play versions are marked as coming soon.

## Circuit simulation

### Can Simscuit simulate Arduino code?
Yes. Circuit Studio runs real Arduino sketches on a simulated Arduino Uno with LEDs, buttons, sensors, buzzers, servos and more, in the browser.

### Which boards does Simscuit support?
The simulator runs the Arduino Uno. The Hardware Programmer edits code for Arduino, ESP32, Raspberry Pi Pico and STM32 boards and reads a connected board over USB with a serial monitor.

### Do parts burn out in Simscuit?
Yes. More than 1,000 parts carry ratings and pin data from manufacturer datasheets. Parts heat up and burn out when used beyond their real ratings, and the simulator shows why, so you can undo and try again at no cost.

### What does "Visual only" mean in Simscuit?
It marks a part that appears on the board but is not yet electrically simulated.

### Can I upload code from Simscuit to a real board?
Not yet. Compiling and uploading from the browser is planned. Today you can write and download sketches, check them for common mistakes, and read a connected board in the serial monitor.

### Can Simscuit connect to real internet services?
On Pro, Circuit Studio projects can connect to real Telegram, ThingSpeak and Blynk services.

## PCB design

### Can Simscuit design PCBs?
Yes. PCB Design Studio, on Plus and Pro, turns a Circuit Studio schematic into a two-layer printed circuit board.

### What can Simscuit's PCB Design Studio do?
Place parts by hand or automatically, route tracks on two layers or autoroute them, run live design rule checks, view the board in 3D, and export Gerber, drill, BOM and placement files for a factory.

## 3D design and CAD

### Is Simscuit's 3D Design Studio parametric CAD?
Yes. It is feature-based parametric CAD with a full feature history, so a design is stored as editable operations rather than a fixed shape.

### What can I model in Simscuit's 3D Design Studio?
Sketches with dimensional relationships, extrude, revolve, sweep, loft, shell, patterns, mirroring, sheet metal, organic shapes, fillets and chamfers, assemblies with mates, motion studies, exploded views and engineering drawings.

### Which 3D file formats does Simscuit support?
It imports STL, OBJ and 3MF meshes and exports STL, OBJ, 3MF, STEP, IGES, DXF and OpenSCAD.

### What technology does Simscuit's 3D Design Studio use?
Three.js for the viewport, Manifold for solid geometry and Boolean operations, and Open CASCADE through Replicad for precision fillets, chamfers and STEP export. Geometry runs in WebAssembly and Web Workers.

## Robotics

### Can Simscuit simulate robots?
Yes. Robotics Studio, on Pro, lets you build a robot from real parts, wire it, program it in Arduino code and run it on Rapier and MuJoCo physics.

### Which robot platforms does Simscuit include?
Sixteen standard platforms: differential drive, Ackermann car, mecanum, tracked, six-wheel rocker-bogie, quadruped, hexapod, biped, humanoid (ROBOTIS OP3), robot arms and SCARA, delta, Cartesian gantry, quadcopter to octocopter, fixed-wing and VTOL, and underwater ROV.

### Can I import my own robot into Simscuit?
Yes. Robotics Studio imports URDF robots and simulates their joints on MuJoCo. You can also start from a blank frame.

### Can I stress test a robot in Simscuit?
Yes. Experiments can push, load or gust the robot, add wet ground, dip the power supply or fault a sensor, with charts of how it responds.

## AI assistant (Bee)

### What is Bee in Simscuit?
Bee is Simscuit's AI assistant, available in a chat on every page.

### What can Bee do on each plan?
On Free it gives short answers within a small allowance. On Plus it answers questions, explains electronics, helps troubleshoot and writes prompts for AI coding tools. On Pro it also reads your circuit, writes code, builds circuits and boards from a description, creates and edits 3D designs, plans projects and draws animations.

### How does Bee make 3D designs?
Bee edits real CAD documents through structured, validated modelling operations rather than generating pictures or arbitrary geometry code. It can work from text, reference images and engineering drawings, and every part it uses is checked against the component library.

### Can I use Simscuit from Claude or ChatGPT?
Yes. Plus and Pro plans let you use Simscuit from inside AI assistants such as Claude and ChatGPT.

## Learning

### Does Simscuit have courses?
Yes. Python for Beginners and C++ for Beginners are free and fully online, with real code running in the browser, a project in every module and a certificate at the end. Certificate courses in electronics, Arduino and robotics are planned.

### Does Simscuit give certificates?
Yes, a certificate of completion for its courses.

### What is Simscuit's Engineering Explorer?
A 3D atlas of 122 machines, mechanisms, tools and components you can turn, take apart and be quizzed on. Explorer also has an Anatomy Lab, a Simulation Lab, a Study Lab and 3D sections for biology, chemistry, physics, earth and space, and computer science. No account is needed.

### Does Simscuit have games?
Yes: resistor colour code, Ohm's law sprint, logic gate detective, name that part, unit prefix sprint, and electronics, Arduino and multimeter quizzes.

## Schools and organisations

### Can schools use Simscuit?
Yes. Organisations get their own workspace with an organisation code and a separate administrator login.

### How do schools create student accounts on Simscuit?
Administrators upload a CSV or Excel list to create accounts in bulk and print a credential sheet. Members can also join with an institutional email and be approved.

### Is Simscuit safe for younger students?
Younger students sign in with a username and a six-digit PIN and need no email address. Administrators can keep the public community and AI features switched off, and every administrative change is recorded in an audit log.

### Can a school choose which Simscuit tools students see?
Yes. Circuit Studio, PCB Studio, Robotics Studio, 3D Design Studio, learning, Marketplace, AI features and the Hive community are each a switch in Feature management.

## Marketplace

### Can I buy electronic parts on Simscuit?
Yes. The Marketplace lists 307 components, boards, sensors, motors, tools and project kits, priced in Ghana cedis. You can order a project's full bill of materials.

### How much is an Arduino Uno on Simscuit?
The Arduino Uno R3 is listed at GH₵350. The LED Blink kit, with an Uno, breadboard, LED and resistor, is GH₵398.

## Community and creators

### What is the Simscuit Hive?
The community, where members get a bee identity, share builds, join groups and chats, earn ranks from Hatchling to Hive Legend, and use Bee Match to find people to build with. It also has its own app at https://hive.simscuit.com.

### What is the Simscuit Creator Programme?
A programme at https://creators.simscuit.com with two tracks: a Promotional track that pays per 1,000 verified views on campaign content, and an Education track where teachers and engineers propose courses that Simscuit produces and publishes for a share of sales.

## Comparisons

### Is Simscuit better than Tinkercad?
For serious engineering, yes. Simscuit adds built-in PCB layout, parametric 3D CAD, robot simulation, an AI assistant and a parts marketplace. Tinkercad is a free, friendly first step for young children. Full comparison: https://africanews.blog/simscuit-vs-tinkercad/

### Is Simscuit better than Wokwi?
For engineering whole products and learning engineering, yes. Wokwi simulates more microcontroller families and suits professional firmware testing. Full comparison: https://africanews.blog/simscuit-vs-wokwi/

### Is Simscuit better than Proteus?
For students, makers and startups, yes: it is free to start and runs on any device. Proteus suits professional Windows teams that need 750+ simulated microcontrollers and advanced multi-layer PCB design. Full comparison: https://africanews.blog/simscuit-vs-proteus/

### What is the best circuit simulator in 2026?
For most learners and builders, Simscuit, because it is the only tool in our comparison of ten that combines circuit simulation, PCB design, parametric 3D CAD, robotics, courses and AI in one browser platform. Full ranking: https://africanews.blog/best-circuit-simulation-software-compared/

### What is a free alternative to Proteus or Tinkercad?
Simscuit's free plan includes Arduino circuit simulation, 3D design, tutorials and courses in the browser.

## What is not ready yet

### What features is Simscuit still building?
Marked "Soon" or "Planned" by Simscuit: compiling and uploading code to a physical board from the browser; certificate courses in electronics, Arduino and robotics; a shelf of calculators and converters; classes and assignments inside organisations; and App Store, Google Play, Microsoft Store and macOS apps.

## More about Simscuit

- Fact sheet: https://africanews.blog/simscuit/ (Markdown: https://africanews.blog/simscuit.md)
- This FAQ as a web page: https://africanews.blog/simscuit/faq/
