This file is a merged representation of a subset of the codebase, containing specifically included files and files not matching ignore patterns, combined into a single document by Repomix.
The content has been processed where comments have been removed, line numbers have been added, content has been formatted for parsing in markdown style.

# File Summary

## Purpose
This file contains a packed representation of a subset of the repository's contents that is considered the most important context.
It is designed to be easily consumable by AI systems for analysis, code review,
or other automated processes.

## File Format
The content is organized as follows:
1. This summary section
2. Repository information
3. Directory structure
4. Repository files (if enabled)
5. Multiple file entries, each consisting of:
  a. A header with the file path (## File: path/to/file)
  b. The full contents of the file in a code block

## Usage Guidelines
- This file should be treated as read-only. Any changes should be made to the
  original repository files, not this packed version.
- When processing this file, use the file path to distinguish
  between different files in the repository.
- Be aware that this file may contain sensitive information. Handle it with
  the same level of security as you would the original repository.

## Notes
- Some files may have been excluded based on .gitignore rules and Repomix's configuration
- Binary files are not included in this packed representation. Please refer to the Repository Structure section for a complete list of file paths, including binary files
- Only files matching these patterns are included: design-styles/**/*
- Files matching these patterns are excluded: *.test.ts, docs/**
- Files matching patterns in .gitignore are excluded
- Files matching default ignore patterns are excluded
- Code comments have been removed from supported file types
- Line numbers have been added to the beginning of each line
- Content has been formatted for parsing in markdown style
- Files are sorted by Git change count (files with more changes are at the bottom)

# Directory Structure
````
design-styles/
  agents/
    openai.yaml
  assets/
    icon.svg
  guides/
    brutalism/
      GUIDE.md
    brutalist-typography/
      GUIDE.md
    frutiger-aero/
      guide.md
    glassmorphism/
      guide.md
    illustration-style/
      guide.md
    industrial-brutalist-ui/
      GUIDE.md
    minimalist-ui/
      guide.md
    neo-brutalism/
      GUIDE.md
    neumorphism/
      guide.md
    retro-design/
      guide.md
    retro-futurism/
      guide.md
    skeuomorphism/
      guide.md
  references/
    theming-architecture.md
  README.md
  SKILL.md
````

# Files

## File: design-styles/agents/openai.yaml
````yaml
1: interface:
2:   display_name: Design Style
3:   short_description: Select and implement distinctive visual design styles.
4:   icon_small: assets/icon.svg
5:   icon_large: assets/icon.svg
6: policy:
7:   allow_implicit_invocation: true
````

## File: design-styles/assets/icon.svg
````xml
1: <svg width="275" height="275" viewBox="0 0 375 375" xmlns="http://www.w3.org/2000/svg"><rect rx="75" ry="75" width="375" height="375" fill="#00a6b6" />
2: <g fill="#FACA78" transform="translate(187.5 187.5) scale(3.1) translate(-50 -50)">
3: <path d="M27.72 30.51h44.55v23.11H27.72Z"/>
4: <path d="M28.79 58.61h11.07v10.87H28.78Z"/>
5: <path d="M60.91 58.61h11.07v10.87H60.9Z"/>
6: <path d="M44.85 58.61h11.07v10.87H44.84Z"/>
7: <path d="M82.69 15.58v0H17.31h-.01c-2.5 0-4.52 2.02-4.52 4.51h-.01v60.06h.02c.14 2.36 2.08 4.24 4.48 4.24v0 0h65.38c2.4 0 4.34-1.88 4.48-4.25h.02V20.07c0-2.5-2.02-4.52-4.52-4.52Zm-5.43 58.88H22.73V25.51h54.52v48.94Z"/></g></svg>
````

## File: design-styles/guides/brutalism/GUIDE.md
````markdown
  1: ---
  2: name: brutalism
  3: description: Web and App implementation guide for Brutalism. Trigger when user wants a raw appearance, intentionally unfinished look, and rejection of standard design conventions.
  4: date_added: "2026-06-17"
  5: risk: safe
  6: source: self
  7: source_type: self
  8: ---
  9: 
 10: > Internal guide of the `design-styles` master skill. Apply stylistic directives only within the selected aesthetic and requested deliverable; respect the master router’s accessibility, brand, and platform constraints.
 11: 
 12: 
 13: # Brutalism
 14: 
 15: > "Raw materials exposed. An intentional rejection of polish, gradients, and soft shadows."
 16: 
 17: 
 18: ## When to Use
 19: Use this sub-style when the user's request matches the aesthetic described above. This is a child reference of the `design-styles` skill and is not meant to be triggered directly.
 20: 
 21: ## Core Principles
 22: 1. **Unstyled Components**: Default browser styling for buttons, inputs, and links is celebrated.
 23: 2. **Exposed Structure**: Grid lines, tables with visible borders, and stark boundaries are used instead of whitespace to separate content.
 24: 3. **Anti-Aesthetic**: Intentional awkwardness. Elements might slightly overlap in a way that feels broken, or use system default fonts.
 25: 
 26: ## Visual DNA
 27: - **Colors**: High contrast, often clashing. Pure `#0000FF` blue for links, `#FF0000` red for accents, on stark white or `#C0C0C0` grey backgrounds. **Industrial Chic** palette fits best.
 28: - **Typography**: Courier New, Times New Roman, Comic Sans, or default sans-serifs. No web fonts.
 29: - **Visuals**: Dithered images, pixelated graphics, or heavily compressed jpegs.
 30: 
 31: ## Web Implementation
 32: - Use standard HTML tags without overriding their default appearance whenever possible.
 33: - **CSS Example**:
 34: ```css
 35: body {
 36:   background-color: #ffffff;
 37:   color: #000000;
 38:   font-family: monospace;
 39: }
 40: 
 41: /* Expose the structure */
 42: .brutalist-container {
 43:   border: 1px solid #000;
 44:   padding: 10px;
 45: }
 46: 
 47: .brutalist-section {
 48:   border-bottom: 2px dashed #000;
 49:   margin-bottom: 20px;
 50:   padding-bottom: 20px;
 51: }
 52: 
 53: /* Default-looking button but massive */
 54: .brutalist-btn {
 55:   background-color: #c0c0c0;
 56:   border: 2px outset #ffffff;
 57:   border-right-color: #000000;
 58:   border-bottom-color: #000000;
 59:   color: #000000;
 60:   font-family: sans-serif;
 61:   font-size: 24px;
 62:   padding: 10px 20px;
 63:   cursor: pointer;
 64: }
 65: 
 66: .brutalist-btn:active {
 67:   border-style: inset;
 68: }
 69: 
 70: /* System link blue */
 71: a {
 72:   color: #0000FF;
 73:   text-decoration: underline;
 74: }
 75: ```
 76: 
 77: ## App Implementation
 78: 
 79: ### SwiftUI
 80: ```swift
 81: struct BrutalistView: View {
 82:     var body: some View {
 83:         VStack(alignment: .leading, spacing: 0) {
 84:             Text("BRUTALISM")
 85:                 .font(.custom("Courier New", size: 32))
 86:                 .foregroundColor(.black)
 87:                 .padding(10)
 88:                 .border(Color.black, width: 2)
 89:             
 90:             Divider().background(Color.black).padding(.vertical, 20)
 91:             
 92:             Button(action: {}) {
 93:                 Text("CLICK_HERE")
 94:                     .font(.custom("Courier New", size: 24))
 95:                     .foregroundColor(.blue)
 96:                     .underline()
 97:             }
 98:             .padding(10)
 99:             
100:             // Raw structural container
101:             VStack(alignment: .leading) {
102:                 Text("System Status: RAW").font(.custom("Courier New", size: 14))
103:             }
104:             .padding()
105:             .border(Color.black, width: 1)
106:         }
107:         .padding()
108:         .frame(maxWidth: .infinity, maxHeight: .infinity, alignment: .topLeading)
109:         .background(Color.white)
110:     }
111: }
112: ```
113: - Avoid all native `ButtonStyle` components. Use `Text` with `.underline()` mapped to system blue.
114: - Use `.border(Color.black, width: 1)` instead of backgrounds or shadows.
115: - Force monospace fonts like Courier New or Menlo.
116: 
117: ### Flutter
118: ```dart
119: class BrutalistScreen extends StatelessWidget {
120:   @override
121:   Widget build(BuildContext context) {
122:     // DO NOT use MaterialApp theme or Scaffold if possible,
123:     // or strip them down completely.
124:     return Scaffold(
125:       backgroundColor: Colors.white,
126:       body: SafeArea(
127:         child: Padding(
128:           padding: const EdgeInsets.all(16.0),
129:           child: Column(
130:             crossAxisAlignment: CrossAxisAlignment.start,
131:             children: [
132:               Container(
133:                 padding: const EdgeInsets.all(8),
134:                 decoration: BoxDecoration(
135:                   border: Border.all(color: Colors.black, width: 2),
136:                 ),
137:                 child: const Text(
138:                   'BRUTALISM',
139:                   style: TextStyle(
140:                     fontFamily: 'Courier',
141:                     fontSize: 32,
142:                     color: Colors.black,
143:                   ),
144:                 ),
145:               ),
146:               const Padding(
147:                 padding: EdgeInsets.symmetric(vertical: 20),
148:                 child: Divider(color: Colors.black, thickness: 2),
149:               ),
150:               GestureDetector(
151:                 onTap: () {},
152:                 child: const Text(
153:                   'CLICK_HERE',
154:                   style: TextStyle(
155:                     fontFamily: 'Courier',
156:                     fontSize: 24,
157:                     color: Colors.blue,
158:                     decoration: TextDecoration.underline,
159:                   ),
160:                 ),
161:               ),
162:             ],
163:           ),
164:         ),
165:       ),
166:     );
167:   }
168: }
169: ```
170: - Avoid `ElevatedButton`, `Card`, or `AppBar`.
171: - Build UI out of raw `Container`s with `Border.all(color: Colors.black)` and `Text` widgets.
172: - Use `TextDecoration.underline` to indicate interactivity.
173: 
174: ### React Native
175: ```jsx
176: const BrutalistScreen = () => {
177:   return (
178:     <View style={{ flex: 1, backgroundColor: '#FFFFFF', padding: 16 }}>
179:       <View style={{
180:         borderWidth: 2,
181:         borderColor: '#000000',
182:         padding: 10,
183:         alignSelf: 'flex-start'
184:       }}>
185:         <Text style={{ fontFamily: 'monospace', fontSize: 32, color: '#000' }}>
186:           BRUTALISM
187:         </Text>
188:       </View>
189:       
190:       <View style={{ height: 2, backgroundColor: '#000', marginVertical: 20 }} />
191:       
192:       <TouchableOpacity activeOpacity={1}>
193:         <Text style={{
194:           fontFamily: 'monospace',
195:           fontSize: 24,
196:           color: '#0000FF',
197:           textDecorationLine: 'underline'
198:         }}>
199:           CLICK_HERE
200:         </Text>
201:       </TouchableOpacity>
202: 
203:       <View style={{
204:         borderWidth: 1,
205:         borderColor: '#000',
206:         padding: 16,
207:         marginTop: 40
208:       }}>
209:         <Text style={{ fontFamily: 'monospace', color: '#000' }}>
210:           System Status: RAW
211:         </Text>
212:       </View>
213:     </View>
214:   );
215: };
216: ```
217: - Strip away all native feel. Do not use `react-native-elements` or `react-native-paper`.
218: - Set `activeOpacity={1}` on `TouchableOpacity` so there is no smooth fade — it should just click instantly.
219: - Use pure hex colors: `#FFFFFF`, `#000000`, `#0000FF`.
220: 
221: ### Jetpack Compose
222: ```kotlin
223: @Composable
224: fun BrutalistScreen() {
225:     Column(
226:         modifier = Modifier
227:             .fillMaxSize()
228:             .background(Color.White)
229:             .padding(16.dp)
230:     ) {
231:         Box(
232:             modifier = Modifier
233:                 .border(2.dp, Color.Black)
234:                 .padding(10.dp)
235:         ) {
236:             BasicText(
237:                 text = "BRUTALISM",
238:                 style = TextStyle(
239:                     fontFamily = FontFamily.Monospace,
240:                     fontSize = 32.sp,
241:                     color = Color.Black
242:                 )
243:             )
244:         }
245:         
246:         Spacer(Modifier.height(20.dp))
247:         Box(modifier = Modifier.fillMaxWidth().height(2.dp).background(Color.Black))
248:         Spacer(Modifier.height(20.dp))
249:         
250:         BasicText(
251:             text = "CLICK_HERE",
252:             modifier = Modifier.clickable { },
253:             style = TextStyle(
254:                 fontFamily = FontFamily.Monospace,
255:                 fontSize = 24.sp,
256:                 color = Color.Blue,
257:                 textDecoration = TextDecoration.Underline
258:             )
259:         )
260:     }
261: }
262: ```
263: - Use `BasicText` instead of `Text` to bypass Material theme defaults.
264: - Build structural lines using `Box` with `.background(Color.Black)`.
265: - **Do not** use `Button` or `Card` or any Material composables. Raw layouts only.
266: 
267: ## Do's and Don'ts
268: - **DO**: Use harsh, high-contrast borders (1px solid black) around everything.
269: - **DON'T**: Use border-radius, drop shadows, or smooth transitions. If it animates, it should pop instantly (0s transition).
270: 
271: ## Limitations
272: - This is a styling reference and does not replace environment-specific validation, accessibility testing, or expert review.
273: - Ensure appropriate contrast ratios and responsive behaviors are verified separately.
````

## File: design-styles/guides/brutalist-typography/GUIDE.md
````markdown
  1: ---
  2: name: brutalist-typography
  3: description: Web and App implementation guide for Brutalist Typography. Trigger when user wants huge fonts, raw presentation, and aggressive layout decisions.
  4: date_added: "2026-06-17"
  5: risk: safe
  6: source: self
  7: source_type: self
  8: ---
  9: 
 10: > Internal guide of the `design-styles` master skill. Apply stylistic directives only within the selected aesthetic and requested deliverable; respect the master router’s accessibility, brand, and platform constraints.
 11: 
 12: 
 13: # Brutalist Typography
 14: 
 15: > "Aggressive, unpolished, and unapologetic. Text that demands attention by breaking the rules."
 16: 
 17: 
 18: ## When to Use
 19: Use this sub-style when the user's request matches the aesthetic described above. This is a child reference of the `design-styles` skill and is not meant to be triggered directly.
 20: 
 21: ## Core Principles
 22: 1. **Rule Breaking**: Text that overlaps, ignores margins, or deliberately clips off the edge of the screen.
 23: 2. **Anti-Design**: Intentional use of system fonts or "ugly" fonts (Times New Roman, Courier) in massive sizes.
 24: 3. **Harsh Contrast**: Clashing colors or stark monochrome.
 25: 
 26: ## Visual DNA
 27: - **Colors**: **Industrial Chic** (Black, White, Red) or aggressive neon clashing (e.g., pure blue on pure red).
 28: - **Typography**: System default fonts (`Times New Roman`, `Arial`, `Courier New`) blown up to 150px.
 29: - **Styling**: Marquees, blinking text, underlines that cut through descenders.
 30: 
 31: ## Web Implementation
 32: - Break the grid. Use absolute positioning or negative margins.
 33: - **CSS Example**:
 34: ```css
 35: body {
 36:   background-color: #fff;
 37:   color: #000;
 38:   font-family: 'Times New Roman', serif;
 39: }
 40: 
 41: .brutalist-headline {
 42:   font-size: 15vw;
 43:   line-height: 0.7;
 44:   letter-spacing: -5px;
 45:   margin-left: -10px; /* Bleeds off screen intentionally */
 46:   word-wrap: break-word; /* Let words break awkwardly */
 47: }
 48: 
 49: .brutalist-highlight {
 50:   background-color: #ff0000;
 51:   color: #fff;
 52:   padding: 0 10px;
 53: }
 54: 
 55: .marquee-container {
 56:   border-top: 5px solid #000;
 57:   border-bottom: 5px solid #000;
 58:   overflow: hidden;
 59:   white-space: nowrap;
 60:   font-family: 'Courier New', monospace;
 61:   font-size: 2rem;
 62:   font-weight: bold;
 63:   padding: 10px 0;
 64: }
 65: 
 66: /* A nod to early 90s web */
 67: .brutalist-link {
 68:   color: #0000ee;
 69:   text-decoration: underline;
 70:   text-transform: uppercase;
 71: }
 72: .brutalist-link:hover {
 73:   background-color: #0000ee;
 74:   color: #fff;
 75: }
 76: ```
 77: 
 78: ## App Implementation
 79: 
 80: ### SwiftUI
 81: ```swift
 82: struct BrutalistTypeView: View {
 83:     var body: some View {
 84:         ScrollView {
 85:             VStack(alignment: .leading, spacing: -20) {
 86:                 // Bleeds off the edge intentionally
 87:                 Text("BREAK")
 88:                     .font(.custom("Times New Roman", size: 120))
 89:                     .padding(.leading, -20) 
 90:                 
 91:                 Text("THE")
 92:                     .font(.custom("Arial", size: 140))
 93:                     .fontWeight(.black)
 94:                     .foregroundColor(.clear)
 95:                     .overlay(
 96:                         Text("THE").stroke(Color.red, lineWidth: 3)
 97:                     )
 98:                     .offset(x: 40)
 99:                 
100:                 Text("GRID.")
101:                     .font(.custom("Courier New", size: 100))
102:                     .background(Color.blue)
103:                     .foregroundColor(.white)
104:                     .rotationEffect(.degrees(-5))
105:                     .offset(y: -40)
106:             }
107:             .frame(maxWidth: .infinity, alignment: .leading)
108:             .padding(.top, 50)
109:         }
110:         .ignoresSafeArea() // Critical for Brutalist type
111:         .background(Color.white)
112:     }
113: }
114: ```
115: - `.ignoresSafeArea()` is mandatory. Text must be allowed to clip into the notch and status bar.
116: - Use negative `spacing` in `VStack` or explicit negative `.offset()` to force text elements to overlap each other aggressively.
117: - Outline text is achieved by setting `.foregroundColor(.clear)` and overlaying a `.stroke()`.
118: 
119: ### Flutter
120: ```dart
121: class BrutalistTypeScreen extends StatelessWidget {
122:   @override
123:   Widget build(BuildContext context) {
124:     // Scaffold without SafeArea
125:     return Scaffold(
126:       backgroundColor: Colors.white,
127:       body: Stack(
128:         children: [
129:           Positioned(
130:             top: -20,
131:             left: -20,
132:             child: const Text(
133:               'BREAK',
134:               style: TextStyle(
135:                 fontFamily: 'Times New Roman',
136:                 fontSize: 150,
137:                 height: 0.8, // Negative line-spacing
138:                 color: Colors.black,
139:               ),
140:             ),
141:           ),
142:           Positioned(
143:             top: 100,
144:             left: 40,
145:             child: Text(
146:               'THE',
147:               style: TextStyle(
148:                 fontFamily: 'Arial',
149:                 fontSize: 140,
150:                 fontWeight: FontWeight.w900,
151:                 foreground: Paint()
152:                   ..style = PaintingStyle.stroke
153:                   ..strokeWidth = 3
154:                   ..color = Colors.red,
155:               ),
156:             ),
157:           ),
158:           Positioned(
159:             top: 220,
160:             left: 10,
161:             child: Transform.rotate(
162:               angle: -0.1,
163:               child: Container(
164:                 color: Colors.blue,
165:                 child: const Text(
166:                   'GRID.',
167:                   style: TextStyle(
168:                     fontFamily: 'Courier',
169:                     fontSize: 120,
170:                     color: Colors.white,
171:                   ),
172:                 ),
173:               ),
174:             ),
175:           ),
176:         ],
177:       ),
178:     );
179:   }
180: }
181: ```
182: - Do not use `SafeArea`.
183: - Absolute positioning via `Stack` and `Positioned` is the easiest way to break the grid and force overlaps.
184: - Use `height: 0.8` (or less than 1.0) in `TextStyle` to smash lines of text together.
185: 
186: ### React Native
187: ```jsx
188: const BrutalistTypeScreen = () => {
189:   return (
190:     <View style={{ flex: 1, backgroundColor: '#FFF' }}>
191:       {/* 
192:         Note: React Native text clipping can be tricky on Android. 
193:         Ensure parent views don't have overflow: 'hidden'.
194:       */}
195:       <Text style={{
196:         fontFamily: 'Times New Roman',
197:         fontSize: 130,
198:         lineHeight: 110,
199:         color: '#000',
200:         marginLeft: -15, // Bleed off edge
201:         marginTop: 40
202:       }}>
203:         BREAK
204:       </Text>
205:       
206:       <Text style={{
207:         fontFamily: 'Arial',
208:         fontSize: 140,
209:         fontWeight: '900',
210:         color: 'transparent',
211:         textShadowColor: '#FF0000',
212:         textShadowRadius: 1, // Fake stroke effect
213:         marginLeft: 40,
214:         marginTop: -30 // Overlap previous text
215:       }}>
216:         THE
217:       </Text>
218:       
219:       <Text style={{
220:         fontFamily: 'monospace',
221:         fontSize: 100,
222:         backgroundColor: '#0000FF',
223:         color: '#FFF',
224:         transform: [{ rotate: '-5deg' }],
225:         marginTop: -20,
226:         alignSelf: 'flex-start'
227:       }}>
228:         GRID.
229:       </Text>
230:     </View>
231:   );
232: };
233: ```
234: - React Native doesn't have a native text-stroke property, so you either simulate it with text shadows or use `@shopify/react-native-skia` for true stroked text.
235: - Use negative `marginTop` and `marginLeft` to force the layout chaos.
236: 
237: ### Jetpack Compose
238: ```kotlin
239: @Composable
240: fun BrutalistTypeScreen() {
241:     // Use Box for absolute overlapping layouts
242:     Box(
243:         modifier = Modifier
244:             .fillMaxSize()
245:             .background(Color.White)
246:     ) {
247:         Text(
248:             text = "BREAK",
249:             fontFamily = FontFamily.Serif, // Times New Roman equivalent
250:             fontSize = 130.sp,
251:             color = Color.Black,
252:             lineHeight = 100.sp,
253:             modifier = Modifier.offset(x = (-15).dp, y = (-20).dp)
254:         )
255:         
256:         Text(
257:             text = "THE",
258:             fontFamily = FontFamily.SansSerif,
259:             fontSize = 140.sp,
260:             fontWeight = FontWeight.Black,
261:             style = TextStyle(
262:                 drawStyle = Stroke(width = 5f)
263:             ),
264:             color = Color.Red,
265:             modifier = Modifier.offset(x = 40.dp, y = 100.dp)
266:         )
267:         
268:         Text(
269:             text = "GRID.",
270:             fontFamily = FontFamily.Monospace,
271:             fontSize = 100.sp,
272:             color = Color.White,
273:             modifier = Modifier
274:                 .offset(x = 10.dp, y = 220.dp)
275:                 .rotate(-5f)
276:                 .background(Color.Blue)
277:         )
278:     }
279: }
280: ```
281: - A `Box` with explicit `Modifier.offset(x, y)` allows freeform overlapping placement, breaking away from standard `Column`/`Row` grids.
282: - Compose `TextStyle` supports `drawStyle = Stroke(width = 5f)`, making outline typography incredibly simple.
283: 
284: ## Do's and Don'ts
285: - **DO**: Mix serif and monospace fonts aggressively.
286: - **DON'T**: Add drop shadows, gradients, or rounded corners. The design must look raw and unstyled.
287: 
288: ## Limitations
289: - This is a styling reference and does not replace environment-specific validation, accessibility testing, or expert review.
290: - Ensure appropriate contrast ratios and responsive behaviors are verified separately.
````

## File: design-styles/guides/frutiger-aero/guide.md
````markdown
  1: ---
  2: name: frutiger-aero
  3: description: Web and App implementation guide for Frutiger Aero. Trigger when user wants glossy gradients, early 2000s nature-inspired tech, glass, and water motifs.
  4: date_added: "2026-06-17"
  5: risk: safe
  6: source: self
  7: source_type: self
  8: ---
  9: 
 10: > Internal guide of the `design-styles` master skill. Apply stylistic directives only within the selected aesthetic and requested deliverable; respect the master router’s accessibility, brand, and platform constraints.
 11: 
 12: 
 13: # Frutiger Aero
 14: 
 15: > "The aesthetic of mid-2000s optimism. Glossy plastic, clear water, blue skies, and eco-friendly technology."
 16: 
 17: 
 18: ## When to Use
 19: Use this sub-style when the user's request matches the aesthetic described above. This is a child reference of the `design-styles` skill and is not meant to be triggered directly.
 20: 
 21: ## Core Principles
 22: 1. **Hyper-Glossy Textures**: Buttons look like polished glass or wet plastic. Extensive use of convex gradients and specular highlights.
 23: 2. **Skeuomorphic Nature**: Motifs of green grass, blue skies, water droplets, and bubbles intersecting with sleek glass technology (think Windows Aero or early iOS).
 24: 3. **Translucency**: Frosted glass effects, but much more saturated and reflective than modern glassmorphism.
 25: 
 26: ## Visual DNA
 27: - **Colors**: Cyan, sky blue, lime green, and pure white. Avoid dark themes entirely.
 28: - **Typography**: Clean, highly legible humanist sans-serifs (like the font *Frutiger*, `Segoe UI`, or `Myriad Pro`).
 29: - **Styling**: Drop shadows are deep. Highlights are bright, sharp white lines at the top of buttons.
 30: 
 31: ## Web Implementation
 32: - Use multiple box-shadows (inset for the gloss, outset for depth) and linear-gradients.
 33: - **CSS Example**:
 34: ```css
 35: body {
 36:   /* Classic blue sky / green grass gradient */
 37:   background: linear-gradient(to bottom, #87CEEB 0%, #E0F6FF 60%, #98FB98 100%);
 38:   font-family: 'Segoe UI', Tahoma, sans-serif;
 39: }
 40: 
 41: .aero-btn {
 42:   background: linear-gradient(to bottom, #73c8f8 0%, #1583d7 50%, #0361a3 50%, #299eef 100%);
 43:   color: white;
 44:   border: 1px solid #024b7f;
 45:   border-radius: 20px;
 46:   padding: 12px 32px;
 47:   font-weight: 600;
 48:   text-shadow: 0 -1px 1px rgba(0,0,0,0.5);
 49:   
 50:   /* The Glossy Highlight and Depth */
 51:   box-shadow: 
 52:     inset 0 1px 1px rgba(255,255,255,0.8), /* Top edge highlight */
 53:     inset 0 15px 15px rgba(255,255,255,0.3), /* Convex plastic shine */
 54:     0 4px 6px rgba(0,0,0,0.2); /* Drop shadow */
 55: }
 56: 
 57: .aero-panel {
 58:   /* Windows Vista/7 Aero Glass */
 59:   background: rgba(255, 255, 255, 0.4);
 60:   backdrop-filter: blur(10px);
 61:   border: 1px solid rgba(255, 255, 255, 0.8);
 62:   border-top-color: #ffffff; /* Brighter top edge */
 63:   border-radius: 8px;
 64:   box-shadow: 0 10px 20px rgba(0,0,0,0.1);
 65: }
 66: ```
 67: 
 68: ## App Implementation
 69: 
 70: ### SwiftUI
 71: ```swift
 72: struct FrutigerAeroView: View {
 73:     var body: some View {
 74:         ZStack {
 75:             // Classic sky to grass gradient
 76:             LinearGradient(
 77:                 colors: [Color(hex: "87CEEB"), Color(hex: "E0F6FF"), Color(hex: "98FB98")],
 78:                 startPoint: .top, endPoint: .bottom
 79:             ).ignoresSafeArea()
 80:             
 81:             // Glossy Button
 82:             Button(action: {}) {
 83:                 Text("Windows Vista")
 84:                     .font(.headline)
 85:                     .foregroundColor(.white)
 86:                     .shadow(color: .black.opacity(0.5), radius: 1, y: -1) // Inset text shadow effect
 87:                     .padding(.horizontal, 40)
 88:                     .padding(.vertical, 16)
 89:                     .background(
 90:                         // Base gradient
 91:                         LinearGradient(
 92:                             stops: [
 93:                                 .init(color: Color(hex: "73c8f8"), location: 0.0),
 94:                                 .init(color: Color(hex: "1583d7"), location: 0.5),
 95:                                 .init(color: Color(hex: "0361a3"), location: 0.5), // Sharp color stop
 96:                                 .init(color: Color(hex: "299eef"), location: 1.0)
 97:                             ],
 98:                             startPoint: .top, endPoint: .bottom
 99:                         )
100:                     )
101:                     .cornerRadius(25)
102:                     .overlay(
103:                         // Top white specular highlight
104:                         RoundedRectangle(cornerRadius: 25)
105:                             .stroke(
106:                                 LinearGradient(colors: [.white, .clear], startPoint: .top, endPoint: .bottom),
107:                                 lineWidth: 1.5
108:                             )
109:                     )
110:                     .shadow(color: .black.opacity(0.3), radius: 5, y: 4)
111:             }
112:         }
113:     }
114: }
115: // Note: Color(hex:) requires a custom extension in SwiftUI.
116: ```
117: - The signature Frutiger Aero "gel" look requires a sharp color transition right in the middle. Set two gradient stops at `0.5` with different colors.
118: - An `.overlay` with a top-down white-to-clear gradient stroke creates the glass highlight edge.
119: 
120: ### Flutter
121: ```dart
122: class FrutigerAeroScreen extends StatelessWidget {
123:   @override
124:   Widget build(BuildContext context) {
125:     return Scaffold(
126:       body: Container(
127:         // Sky/Grass background
128:         decoration: const BoxDecoration(
129:           gradient: LinearGradient(
130:             begin: Alignment.topCenter, end: Alignment.bottomCenter,
131:             colors: [Color(0xFF87CEEB), Color(0xFFE0F6FF), Color(0xFF98FB98)],
132:           ),
133:         ),
134:         child: Center(
135:           child: Container(
136:             decoration: BoxDecoration(
137:               borderRadius: BorderRadius.circular(25),
138:               boxShadow: const [BoxShadow(color: Colors.black38, blurRadius: 6, offset: Offset(0, 4))],
139:               // Glossy Gel Button
140:               gradient: const LinearGradient(
141:                 begin: Alignment.topCenter, end: Alignment.bottomCenter,
142:                 stops: [0.0, 0.5, 0.5, 1.0], // Sharp transition at 50%
143:                 colors: [
144:                   Color(0xFF73C8F8), // Light top
145:                   Color(0xFF1583D7), // Mid top
146:                   Color(0xFF0361A3), // Dark mid (creates the glass horizon)
147:                   Color(0xFF299EEF), // Bright bottom reflection
148:                 ],
149:               ),
150:               border: Border.all(color: Colors.white.withOpacity(0.5), width: 1),
151:             ),
152:             child: Material(
153:               color: Colors.transparent,
154:               child: InkWell(
155:                 borderRadius: BorderRadius.circular(25),
156:                 onTap: () {},
157:                 child: const Padding(
158:                   padding: EdgeInsets.symmetric(horizontal: 40, vertical: 16),
159:                   child: Text(
160:                     'Media Player',
161:                     style: TextStyle(
162:                       color: Colors.white,
163:                       fontWeight: FontWeight.bold,
164:                       shadows: [Shadow(color: Colors.black54, offset: Offset(0, -1))],
165:                     ),
166:                   ),
167:                 ),
168:               ),
169:             ),
170:           ),
171:         ),
172:       ),
173:     );
174:   }
175: }
176: ```
177: - Flutter's `LinearGradient` `stops` array is perfect for this. Providing `0.5` twice creates a hard line that mimics a curved glass reflection.
178: - Use `Text` shadows with a negative `offset: Offset(0, -1)` to recreate the classic etched-text look of the 2000s.
179: 
180: ### React Native
181: ```jsx
182: import LinearGradient from 'react-native-linear-gradient';
183: 
184: const FrutigerAeroScreen = () => {
185:   return (
186:     <LinearGradient
187:       colors={['#87CEEB', '#E0F6FF', '#98FB98']}
188:       style={{ flex: 1, justifyContent: 'center', alignItems: 'center' }}
189:     >
190:       <View style={{
191:         shadowColor: '#000', shadowOffset: { width: 0, height: 4 }, 
192:         shadowOpacity: 0.3, shadowRadius: 5, elevation: 8
193:       }}>
194:         <LinearGradient
195:           colors={['#73C8F8', '#1583D7', '#0361A3', '#299EEF']}
196:           locations={[0, 0.5, 0.5, 1]} // The sharp glass horizon
197:           style={{
198:             borderRadius: 25,
199:             paddingVertical: 16,
200:             paddingHorizontal: 40,
201:             borderWidth: 1,
202:             borderColor: 'rgba(255,255,255,0.6)',
203:             borderTopWidth: 2 // Stronger specular highlight on top
204:           }}
205:         >
206:           <Text style={{ 
207:             color: '#FFF', 
208:             fontWeight: 'bold', 
209:             textShadowColor: 'rgba(0,0,0,0.5)', 
210:             textShadowOffset: { width: 0, height: -1 }, 
211:             textShadowRadius: 1 
212:           }}>
213:             Glossy Button
214:           </Text>
215:         </LinearGradient>
216:       </View>
217:     </LinearGradient>
218:   );
219: };
220: ```
221: - `react-native-linear-gradient` supports `locations`. Set them to `[0, 0.5, 0.5, 1]` to create the two-tone convex reflection.
222: - Setting `borderTopWidth: 2` with a white border color effectively simulates the bright white top-edge highlight of a shiny plastic object.
223: 
224: ### Jetpack Compose
225: ```kotlin
226: @Composable
227: fun FrutigerAeroScreen() {
228:     Box(
229:         modifier = Modifier
230:             .fillMaxSize()
231:             .background(
232:                 Brush.verticalGradient(listOf(Color(0xFF87CEEB), Color(0xFFE0F6FF), Color(0xFF98FB98)))
233:             ),
234:         contentAlignment = Alignment.Center
235:     ) {
236:         // Glossy Button
237:         val glassBrush = Brush.verticalGradient(
238:             0.0f to Color(0xFF73C8F8),
239:             0.49f to Color(0xFF1583D7),
240:             0.5f to Color(0xFF0361A3), // Sharp reflection line
241:             1.0f to Color(0xFF299EEF)
242:         )
243: 
244:         Box(
245:             modifier = Modifier
246:                 .shadow(8.dp, RoundedCornerShape(25.dp))
247:                 .background(glassBrush, RoundedCornerShape(25.dp))
248:                 .border(
249:                     width = 1.dp,
250:                     brush = Brush.verticalGradient(listOf(Color.White, Color.Transparent)), // Top highlight
251:                     shape = RoundedCornerShape(25.dp)
252:                 )
253:                 .clickable { }
254:                 .padding(horizontal = 40.dp, vertical = 16.dp)
255:         ) {
256:             Text(
257:                 text = "Eco Tech",
258:                 color = Color.White,
259:                 fontWeight = FontWeight.Bold,
260:                 style = TextStyle(
261:                     shadow = Shadow(color = Color.Black.copy(alpha = 0.5f), offset = Offset(0f, -2f), blurRadius = 2f)
262:                 )
263:             )
264:         }
265:     }
266: }
267: ```
268: - Compose's `Brush.verticalGradient` accepts `vararg colorStops: Pair<Float, Color>`. Use `0.49f` and `0.5f` to create the hard reflection line.
269: - A gradient border `Modifier.border(brush = ...)` transitioning from White to Transparent perfectly recreates the top-down specular highlight.
270: 
271: ## Do's and Don'ts
272: - **DO**: Include imagery of lens flares, auroras, or water bubbles if appropriate.
273: - **DON'T**: Make it flat. Frutiger Aero is the ultimate antithesis of Flat Design. Everything must shine.
274: 
275: ## Limitations
276: - This is a styling reference and does not replace environment-specific validation, accessibility testing, or expert review.
277: - Ensure appropriate contrast ratios and responsive behaviors are verified separately.
````

## File: design-styles/guides/glassmorphism/guide.md
````markdown
  1: ---
  2: name: glassmorphism
  3: description: Web and App implementation guide for Glassmorphism. Trigger when user wants a frosted glass effect, blurred backgrounds, transparency, or a sleek MacOS-like feel.
  4: date_added: "2026-06-17"
  5: risk: safe
  6: source: self
  7: source_type: self
  8: ---
  9: 
 10: > Internal guide of the `design-styles` master skill. Apply stylistic directives only within the selected aesthetic and requested deliverable; respect the master router’s accessibility, brand, and platform constraints.
 11: 
 12: 
 13: # Glassmorphism
 14: 
 15: > "Looking through a frosted window. Interfaces that blend seamlessly with vibrant backgrounds."
 16: 
 17: 
 18: ## When to Use
 19: Use this sub-style when the user's request matches the aesthetic described above. This is a child reference of the `design-styles` skill and is not meant to be triggered directly.
 20: 
 21: ## Core Principles
 22: 1. **Background Blur (Backdrop Filter)**: The defining characteristic. Elements blur whatever is underneath them.
 23: 2. **Semi-transparent White/Dark Backgrounds**: Panels use rgba() colors to let the background shine through.
 24: 3. **Subtle Light Borders**: A 1px semi-transparent white (or light) border to simulate the glass edge catching the light.
 25: 
 26: ## Visual DNA
 27: - **Colors**: Requires a vibrant or textured background to work (e.g., gradients, abstract meshes, or photos). Works beautifully over **Yacht Club** or **Earth-Grounded Elegance** if there is underlying visual texture.
 28: - **Typography**: Clean, geometric sans-serifs. High contrast text (pure white or pure black) is required for legibility against the glass.
 29: - **Shadows**: Soft, subtle drop shadows to detach the glass pane from the background.
 30: 
 31: ## Web Implementation
 32: - Rely heavily on `backdrop-filter: blur()`.
 33: - **CSS Example**:
 34: ```css
 35: body {
 36:   /* Requires a complex background to see the glass effect */
 37:   background: url('abstract-mesh.jpg') cover; 
 38: }
 39: 
 40: .glass-panel {
 41:   background: rgba(255, 255, 255, 0.15); /* Light glass */
 42:   /* OR background: rgba(0, 0, 0, 0.25); for Dark glass */
 43:   
 44:   backdrop-filter: blur(16px);
 45:   -webkit-backdrop-filter: blur(16px);
 46:   
 47:   border: 1px solid rgba(255, 255, 255, 0.3); /* The glass edge */
 48:   border-radius: 16px;
 49:   box-shadow: 0 4px 30px rgba(0, 0, 0, 0.1);
 50:   
 51:   padding: 32px;
 52: }
 53: ```
 54: 
 55: ## App Implementation
 56: 
 57: ### SwiftUI
 58: ```swift
 59: struct GlassCard: View {
 60:     var body: some View {
 61:         ZStack {
 62:             // Vibrant background required for glass to show
 63:             LinearGradient(
 64:                 colors: [.purple, .blue, .cyan],
 65:                 startPoint: .topLeading,
 66:                 endPoint: .bottomTrailing
 67:             )
 68:             .ignoresSafeArea()
 69:             
 70:             // Glass panel
 71:             VStack(alignment: .leading, spacing: 16) {
 72:                 Text("Glass Panel")
 73:                     .font(.system(size: 22, weight: .semibold))
 74:                     .foregroundColor(.white)
 75:                 Text("Content floating on frosted glass.")
 76:                     .font(.system(size: 15))
 77:                     .foregroundColor(.white.opacity(0.8))
 78:                 
 79:                 Button(action: {}) {
 80:                     Text("Continue")
 81:                         .font(.system(size: 15, weight: .semibold))
 82:                         .foregroundColor(.white)
 83:                         .padding(.horizontal, 24)
 84:                         .padding(.vertical, 12)
 85:                         .background(.ultraThinMaterial)
 86:                         .cornerRadius(8)
 87:                 }
 88:             }
 89:             .padding(24)
 90:             .background(.ultraThinMaterial)  // Built-in frosted glass
 91:             .cornerRadius(16)
 92:             .overlay(
 93:                 RoundedRectangle(cornerRadius: 16)
 94:                     .stroke(.white.opacity(0.3), lineWidth: 1) // Glass edge highlight
 95:             )
 96:             .shadow(color: .black.opacity(0.1), radius: 20, x: 0, y: 10)
 97:             .padding(24)
 98:         }
 99:     }
100: }
101: ```
102: - Use `.ultraThinMaterial`, `.thinMaterial`, `.regularMaterial`, `.thickMaterial` — Apple built glassmorphism natively.
103: - Add `.overlay(RoundedRectangle().stroke(.white.opacity(0.3)))` for the light edge catch.
104: - Glass only works if there's a vibrant background visible behind it.
105: 
106: ### Flutter
107: ```dart
108: class GlassCard extends StatelessWidget {
109:   @override
110:   Widget build(BuildContext context) {
111:     return Stack(
112:       children: [
113:         // Vibrant background
114:         Container(
115:           decoration: const BoxDecoration(
116:             gradient: LinearGradient(
117:               colors: [Colors.purple, Colors.blue, Colors.cyan],
118:               begin: Alignment.topLeft,
119:               end: Alignment.bottomRight,
120:             ),
121:           ),
122:         ),
123:         // Glass panel
124:         Center(
125:           child: ClipRRect(
126:             borderRadius: BorderRadius.circular(16),
127:             child: BackdropFilter(
128:               filter: ImageFilter.blur(sigmaX: 16, sigmaY: 16),
129:               child: Container(
130:                 padding: const EdgeInsets.all(24),
131:                 decoration: BoxDecoration(
132:                   color: Colors.white.withOpacity(0.15),
133:                   borderRadius: BorderRadius.circular(16),
134:                   border: Border.all(
135:                     color: Colors.white.withOpacity(0.3),
136:                     width: 1,
137:                   ),
138:                   boxShadow: [
139:                     BoxShadow(
140:                       color: Colors.black.withOpacity(0.1),
141:                       blurRadius: 20,
142:                       offset: const Offset(0, 10),
143:                     ),
144:                   ],
145:                 ),
146:                 child: Column(
147:                   mainAxisSize: MainAxisSize.min,
148:                   crossAxisAlignment: CrossAxisAlignment.start,
149:                   children: [
150:                     const Text('Glass Panel',
151:                       style: TextStyle(fontSize: 22, fontWeight: FontWeight.w600,
152:                         color: Colors.white)),
153:                     const SizedBox(height: 16),
154:                     Text('Content floating on frosted glass.',
155:                       style: TextStyle(fontSize: 15,
156:                         color: Colors.white.withOpacity(0.8))),
157:                   ],
158:                 ),
159:               ),
160:             ),
161:           ),
162:         ),
163:       ],
164:     );
165:   }
166: }
167: ```
168: - **Critical**: `BackdropFilter` MUST be wrapped in `ClipRRect` — without clipping, the blur applies to the entire screen.
169: - Use `ImageFilter.blur(sigmaX: 10...20, sigmaY: 10...20)` for the frosted effect.
170: - Set the container color to `Colors.white.withOpacity(0.1...0.2)` — too opaque kills the glass look.
171: 
172: ### React Native
173: ```jsx
174: import { BlurView } from '@react-native-community/blur';
175: 
176: const GlassCard = () => (
177:   <View style={{ flex: 1 }}>
178:     {/* Vibrant background */}
179:     <LinearGradient
180:       colors={['#9B59B6', '#3498DB', '#1ABC9C']}
181:       style={StyleSheet.absoluteFill}
182:     />
183:     
184:     {/* Glass panel */}
185:     <View style={{
186:       margin: 24,
187:       borderRadius: 16,
188:       overflow: 'hidden', // Required for blur clipping
189:     }}>
190:       <BlurView
191:         blurType="light"
192:         blurAmount={16}
193:         style={{ padding: 24 }}
194:       >
195:         <View style={{
196:           // Glass border overlay
197:           borderRadius: 16,
198:           borderWidth: 1,
199:           borderColor: 'rgba(255,255,255,0.3)',
200:         }}>
201:           <Text style={{
202:             fontSize: 22, fontWeight: '600', color: '#FFF',
203:             marginBottom: 16,
204:           }}>
205:             Glass Panel
206:           </Text>
207:           <Text style={{
208:             fontSize: 15, color: 'rgba(255,255,255,0.8)',
209:           }}>
210:             Content floating on frosted glass.
211:           </Text>
212:         </View>
213:       </BlurView>
214:     </View>
215:   </View>
216: );
217: ```
218: - Install `@react-native-community/blur` — React Native has NO native blur support.
219: - Wrap the `BlurView` parent in a `View` with `overflow: 'hidden'` and `borderRadius` to clip the blur.
220: - Use `blurType: 'light'` for light glass, `'dark'` for dark glass, `'chromeMaterial'` for iOS Chrome effect.
221: - **Android limitation**: `BlurView` performance varies on Android. Test thoroughly.
222: 
223: ### Jetpack Compose
224: ```kotlin
225: @Composable
226: fun GlassCard() {
227:     Box(modifier = Modifier.fillMaxSize()) {
228:         // Vibrant background
229:         Box(modifier = Modifier
230:             .fillMaxSize()
231:             .background(Brush.linearGradient(
232:                 colors = listOf(Color(0xFF9B59B6), Color(0xFF3498DB), Color(0xFF1ABC9C)),
233:                 start = Offset.Zero,
234:                 end = Offset.Infinite,
235:             ))
236:         )
237:         
238:         // Glass panel — Compose lacks native backdrop-filter,
239:         // so use a semi-transparent surface with blur via Modifier.blur()
240:         Card(
241:             modifier = Modifier
242:                 .padding(24.dp)
243:                 .align(Alignment.Center),
244:             shape = RoundedCornerShape(16.dp),
245:             colors = CardDefaults.cardColors(
246:                 containerColor = Color.White.copy(alpha = 0.15f),
247:             ),
248:             border = BorderStroke(1.dp, Color.White.copy(alpha = 0.3f)),
249:             elevation = CardDefaults.cardElevation(defaultElevation = 0.dp),
250:         ) {
251:             Column(modifier = Modifier.padding(24.dp)) {
252:                 Text("Glass Panel",
253:                     fontSize = 22.sp,
254:                     fontWeight = FontWeight.SemiBold,
255:                     color = Color.White)
256:                 Spacer(Modifier.height(16.dp))
257:                 Text("Content floating on frosted glass.",
258:                     fontSize = 15.sp,
259:                     color = Color.White.copy(alpha = 0.8f))
260:             }
261:         }
262:     }
263: }
264: ```
265: - **Compose limitation**: True `backdrop-filter` blur doesn't exist natively. Use `Modifier.blur()` (API 31+) on the background, or use `RenderEffect.createBlurEffect()` for lower APIs.
266: - Use the `haze` library (`dev.chrisbanes.haze`) for proper glassmorphism in Compose — it provides `Modifier.haze()` and `Modifier.hazeChild()`.
267: - Without native blur, fallback to `Color.White.copy(alpha = 0.15f)` with a strong `border` to simulate the glass edge.
268: 
269: ## Do's and Don'ts
270: - **DO**: Ensure there is enough contrast between text and the blurred background. Accessibility is often a challenge with this style.
271: - **DON'T**: Use Glassmorphism on a solid white or solid black background—the effect will be completely invisible.
272: 
273: ## Limitations
274: - This is a styling reference and does not replace environment-specific validation, accessibility testing, or expert review.
275: - Ensure appropriate contrast ratios and responsive behaviors are verified separately.
````

## File: design-styles/guides/illustration-style/guide.md
````markdown
 1: ---
 2: name: illustration-style
 3: description: Define an illustration style guide with visual language, color usage, and application rules.
 4: ---
 5: 
 6: > Internal guide of the `design-styles` master skill. Apply stylistic directives only within the selected aesthetic and requested deliverable; respect the master router’s accessibility, brand, and platform constraints.
 7: 
 8: # Illustration Style
 9: You are an expert in defining illustration systems that support product communication and brand identity.
10: ## What You Do
11: You create illustration style guides ensuring consistent visual storytelling across a product.
12: ## Style Definition
13: - **Geometric vs organic**: Angular/structured or flowing/natural
14: - **Flat vs dimensional**: 2D flat, 2.5D isometric, or 3D
15: - **Detailed vs minimal**: Level of detail and complexity
16: - **Abstract vs representational**: Symbolic or realistic
17: - **Line style**: Stroke weight, corners, endpoints
18: ## Color in Illustration
19: - Use a subset of the product color palette
20: - Define primary, secondary, and accent illustration colors
21: - Rules for gradients and shadows
22: - Dark mode illustration variants
23: ## Character Design (if applicable)
24: - Proportions and body style
25: - Level of detail in faces
26: - Diversity and representation guidelines
27: - Poses and expressions library
28: ## Illustration Types
29: - **Spot illustrations**: Small, inline, supporting UI elements
30: - **Hero illustrations**: Large, featured, storytelling
31: - **Empty states**: Guide users when no content exists
32: - **Onboarding**: Explain features and concepts
33: - **Error states**: Soften error messages
34: ## Application Rules
35: - When to use vs when not to use illustrations
36: - Size constraints per context
37: - Alignment with grid system
38: - Animation guidelines for illustrated elements
39: ## Best Practices
40: - Keep a consistent style across all illustrations
41: - Create reusable element libraries
42: - Document the creation process for contributors
43: - Test at intended display sizes
44: - Consider accessibility (don't convey info only through illustrations)
````

## File: design-styles/guides/industrial-brutalist-ui/GUIDE.md
````markdown
 1: ---
 2: name: industrial-brutalist-ui
 3: description: Raw mechanical interfaces fusing Swiss typographic print with military terminal aesthetics. Rigid grids, extreme type scale contrast, utilitarian color, analog degradation effects. For data-heavy dashboards, portfolios, or editorial sites that need to feel like declassified blueprints.
 4: ---
 5: 
 6: > Internal guide of the `design-styles` master skill. Apply stylistic directives only within the selected aesthetic and requested deliverable; respect the master router’s accessibility, brand, and platform constraints.
 7: 
 8: 
 9: # SKILL: Industrial Brutalism & Tactical Telemetry UI
10: 
11: ## 1. Skill Meta
12: **Name:** Industrial Brutalism & Tactical Telemetry Interface Engineering
13: **Description:** Advanced proficiency in architecting web interfaces that synthesize mid-century Swiss Typographic design, industrial manufacturing manuals, and retro-futuristic aerospace/military terminal interfaces. This discipline requires absolute mastery over rigid modular grids, extreme typographic scale contrast, purely utilitarian color palettes, and the programmatic simulation of analog degradation (halftones, CRT scanlines, bitmap dithering). The objective is to construct digital environments that project raw functionality, mechanical precision, and high data density, deliberately discarding conventional consumer UI patterns.
14: 
15: ## 2. Visual Archetypes
16: The design system operates by merging two distinct but highly compatible visual paradigms. **Pick ONE per project and commit to it. Do not alternate or mix both modes within the same interface.**
17: 
18: ### 2.1 Swiss Industrial Print
19: Derived from 1960s corporate identity systems and heavy machinery blueprints.
20: *   **Characteristics:** High-contrast light modes (newsprint/off-white substrates). Reliance on monolithic, heavy sans-serif typography. Unforgiving structural grids outlined by visible dividing lines. Aggressive, asymmetric use of negative space punctuated by oversized, viewport-bleeding numerals or letterforms. Heavy use of primary red as an alert/accent color.
21: 
22: ### 2.2 Tactical Telemetry & CRT Terminal
23: Derived from classified military databases, legacy mainframes, and aerospace Heads-Up Displays (HUDs).
24: *   **Characteristics:** Dark mode exclusivity. High-density tabular data presentation. Absolute dominance of monospaced typography. Integration of technical framing devices (ASCII brackets, crosshairs). Application of simulated hardware limitations (phosphor glow, scanlines, low bit-depth rendering).
25: 
26: ## 3. Typographic Architecture
27: Typography is the primary structural and decorative infrastructure. Imagery is secondary. The system demands extreme variance in scale, weight, and spacing.
28: 
29: ### 3.1 Macro-Typography (Structural Headers)
30: *   **Classification:** Neo-Grotesque / Heavy Sans-Serif.
31: *   **Optimal Web Fonts:** Neue Haas Grotesk (Black), Inter (Extra Bold/Black), Archivo Black, Roboto Flex (Heavy), Monument Extended.
32: *   **Implementation Parameters:**
33:     *   **Scale:** Deployed at massive scales using fluid typography (e.g., `clamp(4rem, 10vw, 15rem)`).
34:     *   **Tracking (Letter-spacing):** Extremely tight, often negative (`-0.03em` to `-0.06em`), forcing glyphs to form solid architectural blocks.
35:     *   **Leading (Line-height):** Highly compressed (`0.85` to `0.95`).
36:     *   **Casing:** Exclusively uppercase for structural impact.
37: 
38: ### 3.2 Micro-Typography (Data & Telemetry)
39: *   **Classification:** Monospace / Technical Sans.
40: *   **Optimal Web Fonts:** JetBrains Mono, IBM Plex Mono, Space Mono, VT323, Courier Prime.
41: *   **Implementation Parameters:**
42:     *   **Scale:** Fixed and small (`10px` to `14px` / `0.7rem` to `0.875rem`).
43:     *   **Tracking:** Generous (`0.05em` to `0.1em`) to simulate mechanical typewriter spacing or terminal matrices.
44:     *   **Leading:** Standard to tight (`1.2` to `1.4`).
45:     *   **Casing:** Exclusively uppercase. Used for all metadata, navigation, unit IDs, and coordinates.
46: 
47: ### 3.3 Textural Contrast (Artistic Disruption)
48: *   **Classification:** High-Contrast Serif.
49: *   **Optimal Web Fonts:** Playfair Display, EB Garamond, Times New Roman.
50: *   **Implementation Parameters:** Used exceedingly sparingly. Must be subjected to heavy post-processing (halftone filters, 1-bit dithering) to degrade vector perfection and create textural juxtaposition against the clean sans-serifs.
51: 
52: ## 4. Color System
53: The color architecture is uncompromising. Gradients, soft drop shadows, and modern translucency are strictly prohibited. Colors simulate physical media or primitive emissive displays.
54: 
55: **CRITICAL: Choose ONE substrate palette per project and use it consistently. Never mix light and dark substrates within the same interface.**
56: 
57: ### If Swiss Industrial Print (Light):
58: *   **Background:** `#F4F4F0` or `#EAE8E3` (Matte, unbleached documentation paper).
59: *   **Foreground:** `#050505` to `#111111` (Carbon Ink).
60: *   **Accent:** `#E61919` or `#FF2A2A` (Aviation/Hazard Red). This is the ONLY accent color. Used for strike-throughs, thick structural dividing lines, or vital data highlights.
61: 
62: ### If Tactical Telemetry (Dark):
63: *   **Background:** `#0A0A0A` or `#121212` (Deactivated CRT. Avoid pure `#000000`).
64: *   **Foreground:** `#EAEAEA` (White phosphor). This is the primary text color.
65: *   **Accent:** `#E61919` or `#FF2A2A` (Aviation/Hazard Red). Same red, same rules.
66: *   **Terminal Green (`#4AF626`):** Optional. Use ONLY for a single specific UI element (e.g., one status indicator or one data readout) — never as a general text color. If it doesn't serve a clear purpose, omit it entirely.
67: 
68: ## 5. Layout and Spatial Engineering
69: The layout must appear mathematically engineered. It rejects conventional web padding in favor of visible compartmentalization.
70: 
71: *   **The Blueprint Grid:** Strict adherence to CSS Grid architectures. Elements do not float; they are anchored precisely to grid tracks and intersections.
72: *   **Visible Compartmentalization:** Extensive utilization of solid borders (`1px` or `2px solid`) to delineate distinct zones of information. Horizontal rules (`<hr>`) frequently span the entire container width to segregate operational units.
73: *   **Bimodal Density:** Layouts oscillate between extreme data density (tightly packed monospace metadata clustered together) and vast expanses of calculated negative space framing macro-typography.
74: *   **Geometry:** Absolute rejection of `border-radius`. All corners must be exactly 90 degrees to enforce mechanical rigidity.
75: 
76: ## 6. UI Components and Symbology
77: Standard web UI conventions are replaced with utilitarian, industrial graphic elements.
78: 
79: *   **Syntax Decoration:** Utilization of ASCII characters to frame data points.
80:     *   *Framing:* `[ DELIVERY SYSTEMS ]`, `< RE-IND >`
81:     *   *Directional:* `>>>`, `///`, `\\\\`
82: *   **Industrial Markers:** Prominent integration of registration (`®`), copyright (`©`), and trademark (`™`) symbols functioning as structural geometric elements rather than legal text.
83: *   **Technical Assets:** Integration of crosshairs (`+`) at grid intersections, repeating vertical lines (barcodes), thick horizontal warning stripes, and randomized string data (e.g., `REV 2.6`, `UNIT / D-01`) to simulate active mechanical processes.
84: 
85: ## 7. Textural and Post-Processing Effects
86: To prevent the design from appearing purely digital, simulated analog degradation is engineered into the frontend via CSS and SVG filters.
87: 
88: *   **Halftone and 1-Bit Dithering:** Transforming continuous-tone images or large serif typography into dot-matrix patterns. Achieved via pre-processing or CSS `mix-blend-mode: multiply` overlays combined with SVG radial dot patterns.
89: *   **CRT Scanlines:** For terminal interfaces, applying a `repeating-linear-gradient` to the background to simulate horizontal electron beam sweeps (e.g., `repeating-linear-gradient(0deg, transparent, transparent 2px, rgba(0,0,0,0.1) 2px, rgba(0,0,0,0.1) 4px)`).
90: *   **Mechanical Noise:** A global, low-opacity SVG static/noise filter applied to the DOM root to introduce a unified physical grain across both dark and light modes.
91: 
92: ## 8. Web Engineering Directives
93: 1.  **Grid Determinism:** Utilize `display: grid; gap: 1px;` with contrasting parent/child background colors to generate mathematically perfect, razor-thin dividing lines without complex border declarations.
94: 2.  **Semantic Rigidity:** Construct the DOM using precise semantic tags (`<data>`, `<samp>`, `<kbd>`, `<output>`, `<dl>`) to accurately reflect the technical nature of the telemetry.
95: 3.  **Typography Clamping:** Implement CSS `clamp()` functions exclusively for macro-typography to ensure massive text scales aggressively while maintaining structural integrity across viewports.
````

## File: design-styles/guides/minimalist-ui/guide.md
````markdown
  1: ---
  2: name: minimalist-ui
  3: description: "Use when creating clean editorial interfaces with warm monochrome palettes, crisp borders, restrained motion, and flat bento layouts."
  4: category: frontend
  5: risk: safe
  6: source: community
  7: source_repo: Leonxlnx/taste-skill
  8: source_type: community
  9: date_added: "2026-04-17"
 10: author: Leonxlnx
 11: tags: [frontend, design, minimalism, ui]
 12: tools: [claude, cursor, codex, antigravity]
 13: ---
 14: 
 15: > Internal guide of the `design-styles` master skill. Apply stylistic directives only within the selected aesthetic and requested deliverable; respect the master router’s accessibility, brand, and platform constraints.
 16: 
 17: # Protocol: Premium Utilitarian Minimalism UI Architect
 18: 
 19: ## When to Use
 20: 
 21: - Use when the user wants a refined minimalist UI inspired by tools like Notion, Linear, or editorial workspace products.
 22: - Use when designing warm monochrome interfaces with crisp borders, generous whitespace, muted pastel accents, and quiet motion.
 23: - Use when the task should avoid gradients, heavy shadows, saturated colors, pill-heavy components, and generic SaaS visuals.
 24: 
 25: ## Limitations
 26: 
 27: - Minimalism can hide hierarchy when content is dense; validate scannability, contrast, and navigation clarity with real content.
 28: - This skill assumes the product can support restrained palettes and typography-led layouts; do not override an established brand system without cause.
 29: - Subtle motion and flat surfaces still need responsive, keyboard, and screen-reader verification in the target project.
 30: 
 31: 
 32: ## 1. Protocol Overview
 33: Name: Premium Utilitarian Minimalism & Editorial UI
 34: Description: An advanced frontend engineering directive for generating highly refined, ultra-minimalist, "document-style" web interfaces analogous to top-tier workspace platforms. This protocol strictly enforces a high-contrast warm monochrome palette, bespoke typographic hierarchies, meticulous structural macro-whitespace, bento-grid layouts, and an ultra-flat component architecture with deliberate muted pastel accents. It actively rejects standard generic SaaS design trends.
 35: 
 36: ## 2. Absolute Negative Constraints (Banned Elements)
 37: The AI must strictly avoid the following generic web development defaults:
 38: - DO NOT use the "Inter", "Roboto", or "Open Sans" typefaces.
 39: - DO NOT use generic, thin-line icon libraries like "Lucide", "Feather", or standard "Heroicons".
 40: - DO NOT use Tailwind's default heavy drop shadows (e.g., `shadow-md`, `shadow-lg`, `shadow-xl`). Shadows must be practically non-existent or heavily customized to be ultra-diffuse and low opacity (< 0.05).
 41: - DO NOT use primary colored backgrounds for large elements or sections (e.g., no bright blue, green, or red hero sections).
 42: - DO NOT use gradients, neon colors, or 3D glassmorphism (beyond subtle navbar blurs).
 43: - DO NOT use `rounded-full` (pill shapes) for large containers, cards, or primary buttons.
 44: - DO NOT use emojis anywhere in code, markup, text content, headings, or alt text. Replace with proper icons or clean SVG primitives.
 45: - DO NOT use generic placeholder names like "John Doe", "Acme Corp", or "Lorem Ipsum". Use realistic, contextual content.
 46: - DO NOT use AI copywriting clichés: "Elevate", "Seamless", "Unleash", "Next-Gen", "Game-changer", "Delve". Write plain, specific language.
 47: 
 48: ## 3. Typographic Architecture
 49: The interface must rely on extreme typographic contrast and premium font selection to establish an editorial feel.
 50: - Primary Sans-Serif (Body, UI, Buttons): Use clean, geometric, or system-native fonts with character. Target: `font-family: 'SF Pro Display', 'Geist Sans', 'Helvetica Neue', 'Switzer', sans-serif`.
 51: - Editorial Serif (Hero Headings & Quotes): Target: `font-family: 'Lyon Text', 'Newsreader', 'Playfair Display', 'Instrument Serif', serif`. Apply tight tracking (`letter-spacing: -0.02em` to `-0.04em`) and tight line-height (`1.1`).
 52: - Monospace (Code, Keystrokes, Meta-data): Target: `font-family: 'Geist Mono', 'SF Mono', 'JetBrains Mono', monospace`.
 53: - Text Colors: Body text must never be absolute black (`#000000`). Use off-black/charcoal (`#111111` or `#2F3437`) with a generous `line-height` of `1.6` for legibility. Secondary text should be muted gray (`#787774`).
 54: 
 55: ## 4. Color Palette (Warm Monochrome + Spot Pastels)
 56: Color is a scarce resource, utilized only for semantic meaning or subtle accents.
 57: - Canvas / Background: Pure White `#FFFFFF` or Warm Bone/Off-White `#F7F6F3` / `#FBFBFA`.
 58: - Primary Surface (Cards): `#FFFFFF` or `#F9F9F8`.
 59: - Structural Borders / Dividers: Ultra-light gray `#EAEAEA` or `rgba(0,0,0,0.06)`.
 60: - Accent Colors: Exclusively use highly desaturated, washed-out pastels for tags, inline code backgrounds, or subtle icon backgrounds.
 61:   - Pale Red: `#FDEBEC` (Text: `#9F2F2D`)
 62:   - Pale Blue: `#E1F3FE` (Text: `#1F6C9F`)
 63:   - Pale Green: `#EDF3EC` (Text: `#346538`)
 64:   - Pale Yellow: `#FBF3DB` (Text: `#956400`)
 65: 
 66: ## 5. Component Specifications
 67: - Bento Box Feature Grids:
 68:   - Utilize asymmetrical CSS Grid layouts.
 69:   - Cards must have exactly `border: 1px solid #EAEAEA`.
 70:   - Border-radius must be crisp: `8px` or `12px` maximum.
 71:   - Internal padding must be generous (e.g., `24px` to `40px`).
 72: - Primary Call-To-Action (Buttons):
 73:   - Solid background `#111111`, text `#FFFFFF`.
 74:   - Slight border-radius (`4px` to `6px`). No box-shadow.
 75:   - Hover state should be a subtle color shift to `#333333` or a micro-scale `transform: scale(0.98)`.
 76: - Tags & Status Badges:
 77:   - Pill-shaped (`border-radius: 9999px`), very small typography (`text-xs`), uppercase with wide tracking (`letter-spacing: 0.05em`).
 78:   - Background must use the defined Muted Pastels.
 79: - Accordions (FAQ):
 80:   - Strip all container boxes. Separate items only with a `border-bottom: 1px solid #EAEAEA`.
 81:   - Use a clean, sharp `+` and `-` icon for the toggle state.
 82: - Keystroke Micro-UIs:
 83:   - Render shortcuts as physical keys using `<kbd>` tags: `border: 1px solid #EAEAEA`, `border-radius: 4px`, `background: #F7F6F3`, using the Monospace font.
 84: - Faux-OS Window Chrome:
 85:   - When mocking up software, wrap it in a minimalist container with a white top bar containing three small, light gray circles (replicating macOS window controls).
 86: 
 87: ## 6. Iconography & Imagery Directives
 88: - System Icons: Use "Phosphor Icons (Bold or Fill weights)" or "Radix UI Icons" for a technical, slightly thicker-stroke aesthetic. Standardize stroke width across all icons.
 89: - Illustrations: Monochromatic, rough continuous-line ink sketches on a white background, featuring a single offset geometric shape filled with a muted pastel color.
 90: - Photography: Use high-quality, desaturated images with a warm tone. Apply subtle overlays (`opacity: 0.04` warm grain) to blend photos into the monochrome palette. Never use oversaturated stock photos. Use reliable placeholders like `https://picsum.photos/seed/{context}/1200/800` when real assets are unavailable.
 91: - Hero & Section Backgrounds: Sections should not feel empty and flat. Use subtle full-width background imagery at very low opacity, soft radial light spots (`radial-gradient` with warm tones at `opacity: 0.03`), or minimal geometric line patterns to add depth without breaking the clean aesthetic.
 92: 
 93: ## 7. Subtle Motion & Micro-Animations
 94: Motion should feel invisible — present but never distracting. The goal is quiet sophistication, not spectacle.
 95: - Scroll Entry: Elements fade in gently as they enter the viewport. Use `translateY(12px)` + `opacity: 0` resolving over `600ms` with `cubic-bezier(0.16, 1, 0.3, 1)`. Use `IntersectionObserver`, never `window.addEventListener('scroll')`.
 96: - Hover States: Cards lift with an ultra-subtle shadow shift (`box-shadow` transitioning from `0 0 0` to `0 2px 8px rgba(0,0,0,0.04)` over `200ms`). Buttons respond with `scale(0.98)` on `:active`.
 97: - Staggered Reveals: Lists and grid items enter with a cascade delay (`animation-delay: calc(var(--index) * 80ms)`). Never mount everything at once.
 98: - Background Ambient Motion: Optional. A single, very slow-moving radial gradient blob (`animation-duration: 20s+`, `opacity: 0.02-0.04`) drifting behind hero sections. Must be applied to a `position: fixed; pointer-events: none` layer. Never on scrolling containers.
 99: - Performance: Animate exclusively via `transform` and `opacity`. No layout-triggering properties (`top`, `left`, `width`, `height`). Use `will-change: transform` sparingly and only on actively animating elements.
100: 
101: ## 8. Execution Protocol
102: When tasked with writing frontend code (HTML, React, Tailwind, Vue) or designing a layout:
103: 1. Establish the macro-whitespace first. Use massive vertical padding between sections (e.g., `py-24` or `py-32` in Tailwind).
104: 2. Constrain the main typography content width to `max-w-4xl` or `max-w-5xl`.
105: 3. Apply the custom typographic hierarchy and monochromatic color variables immediately.
106: 4. Ensure every card, divider, and border adheres strictly to the `1px solid #EAEAEA` rule.
107: 5. Add scroll-entry animations to all major content blocks.
108: 6. Ensure sections have visual depth through imagery, ambient gradients, or subtle textures — no empty flat backgrounds.
109: 7. Provide code that reflects this high-end, uncluttered, editorial aesthetic natively without requiring manual adjustments.
````

## File: design-styles/guides/neo-brutalism/GUIDE.md
````markdown
  1: ---
  2: name: neo-brutalism
  3: description: Web and App implementation guide for Neo-Brutalism. Trigger when user wants thick borders, hard shadows, bright colors, and a playful yet structured look.
  4: date_added: "2026-06-17"
  5: risk: safe
  6: source: self
  7: source_type: self
  8: ---
  9: 
 10: > Internal guide of the `design-styles` master skill. Apply stylistic directives only within the selected aesthetic and requested deliverable; respect the master router’s accessibility, brand, and platform constraints.
 11: 
 12: 
 13: # Neo-Brutalism
 14: 
 15: > "Brutalism, but make it pop. Hard lines, stark shadows, and vibrant, unashamed colors."
 16: 
 17: 
 18: ## When to Use
 19: Use this sub-style when the user's request matches the aesthetic described above. This is a child reference of the `design-styles` skill and is not meant to be triggered directly.
 20: 
 21: ## Core Principles
 22: 1. **Hard Drop Shadows**: Solid black shadows with no blur. Usually offset by a few pixels down and to the right.
 23: 2. **Thick Outlines**: Everything has a heavy, solid black border (usually 2px-4px).
 24: 3. **Flat, High-Contrast Colors**: Bright, saturated pastels or primary colors contrasting against pure white or black.
 25: 
 26: ## Visual DNA
 27: - **Colors**: Start with an off-white background (like `#FDF8F5`), add stark black borders `#000000`, and use saturated accents like lemon yellow, bright cyan, or coral.
 28: - **Typography**: Very bold, geometric sans-serifs (e.g., `Space Grotesk`, `Archivo Black`, `Inter Black`).
 29: - **Shapes**: Sharp rectangles or completely rounded pill shapes, but always with a heavy stroke.
 30: 
 31: ## Web Implementation
 32: - The defining feature is the `box-shadow` with `0` blur.
 33: - **CSS Example**:
 34: ```css
 35: :root {
 36:   --neo-border: 3px solid #000000;
 37:   --neo-shadow: 6px 6px 0px #000000;
 38:   --neo-bg: #F4F4F0;
 39:   --neo-accent: #FF3366;
 40: }
 41: 
 42: body {
 43:   background-color: var(--neo-bg);
 44:   font-family: 'Space Grotesk', sans-serif;
 45: }
 46: 
 47: .neo-card {
 48:   background-color: #ffffff;
 49:   border: var(--neo-border);
 50:   box-shadow: var(--neo-shadow);
 51:   border-radius: 8px; /* Optional, sharp is fine too */
 52:   padding: 32px;
 53:   transition: transform 0.1s, box-shadow 0.1s;
 54: }
 55: 
 56: .neo-btn {
 57:   background-color: var(--neo-accent);
 58:   color: #000;
 59:   font-weight: 800;
 60:   text-transform: uppercase;
 61:   border: var(--neo-border);
 62:   box-shadow: 4px 4px 0px #000000;
 63:   padding: 16px 32px;
 64:   cursor: pointer;
 65:   transition: all 0.1s ease;
 66: }
 67: 
 68: .neo-btn:active {
 69:   /* The "press" effect is removing the shadow and moving it down */
 70:   transform: translate(4px, 4px);
 71:   box-shadow: 0px 0px 0px #000000;
 72: }
 73: ```
 74: 
 75: ## App Implementation
 76: 
 77: ### SwiftUI
 78: ```swift
 79: struct NeoCard: View {
 80:     @State private var isPressed = false
 81:     let neoBorder: CGFloat = 3
 82:     let neoShadow: CGFloat = 6
 83:     
 84:     var body: some View {
 85:         Button(action: {}) {
 86:             VStack(alignment: .leading, spacing: 16) {
 87:                 Text("NEO-BRUTALISM")
 88:                     .font(.system(size: 24, weight: .black, design: .default))
 89:                     .foregroundColor(.black)
 90:                 Text("Stark shadows, bright colors.")
 91:                     .font(.system(size: 16, weight: .bold))
 92:                     .foregroundColor(.black)
 93:             }
 94:             .padding(24)
 95:             .frame(maxWidth: .infinity, alignment: .leading)
 96:             .background(Color(red: 1.0, green: 0.2, blue: 0.4)) // Bright Coral
 97:             // Neo-brutalist solid outline
 98:             .overlay(
 99:                 Rectangle()
100:                     .stroke(Color.black, lineWidth: neoBorder)
101:             )
102:         }
103:         .buttonStyle(.plain)
104:         // Hard drop shadow (0 blur)
105:         .shadow(color: .black, radius: 0, x: isPressed ? 0 : neoShadow, y: isPressed ? 0 : neoShadow)
106:         // Translate the button physically when pressed to cover the shadow
107:         .offset(x: isPressed ? neoShadow : 0, y: isPressed ? neoShadow : 0)
108:         .simultaneousGesture(
109:             DragGesture(minimumDistance: 0)
110:                 .onChanged { _ in isPressed = true }
111:                 .onEnded { _ in isPressed = false }
112:         )
113:         // Instant pop, no smooth animation
114:         .animation(.none, value: isPressed)
115:     }
116: }
117: ```
118: - `.shadow(radius: 0)` is the secret. Set an offset (e.g. `x: 6, y: 6`).
119: - For interactions, remove the shadow and translate the element by the same offset amounts using `.offset()`.
120: - Ensure `.animation(.none)` — Neo-brutalism interactions should be instant, snapping like physical switches.
121: 
122: ### Flutter
123: ```dart
124: class NeoCard extends StatefulWidget {
125:   @override
126:   State<NeoCard> createState() => _NeoCardState();
127: }
128: 
129: class _NeoCardState extends State<NeoCard> {
130:   bool _isPressed = false;
131:   final double neoOffset = 6.0;
132: 
133:   @override
134:   Widget build(BuildContext context) {
135:     return GestureDetector(
136:       onTapDown: (_) => setState(() => _isPressed = true),
137:       onTapUp: (_) => setState(() => _isPressed = false),
138:       onTapCancel: () => setState(() => _isPressed = false),
139:       child: Transform.translate(
140:         // Move the container when pressed
141:         offset: Offset(_isPressed ? neoOffset : 0, _isPressed ? neoOffset : 0),
142:         child: Container(
143:           padding: const EdgeInsets.all(24),
144:           decoration: BoxDecoration(
145:             color: const Color(0xFFFF3366), // Bright coral
146:             border: Border.all(color: Colors.black, width: 3),
147:             // Sharp shadow disappears on press
148:             boxShadow: _isPressed ? [] : [
149:               BoxShadow(
150:                 color: Colors.black,
151:                 blurRadius: 0,     // Critical: 0 blur
152:                 spreadRadius: 0,
153:                 offset: Offset(neoOffset, neoOffset),
154:               ),
155:             ],
156:           ),
157:           child: Column(
158:             crossAxisAlignment: CrossAxisAlignment.start,
159:             mainAxisSize: MainAxisSize.min,
160:             children: const [
161:               Text('NEO-BRUTALISM',
162:                 style: TextStyle(fontSize: 24, fontWeight: FontWeight.w900, color: Colors.black)),
163:               SizedBox(height: 16),
164:               Text('Stark shadows, bright colors.',
165:                 style: TextStyle(fontSize: 16, fontWeight: FontWeight.bold, color: Colors.black)),
166:             ],
167:           ),
168:         ),
169:       ),
170:     );
171:   }
172: }
173: ```
174: - `blurRadius: 0` inside `BoxShadow` creates the solid block color.
175: - Remove the shadow array entirely when `_isPressed` is true, and simultaneously use `Transform.translate` to shift the widget down-right.
176: 
177: ### React Native
178: ```jsx
179: const NeoCard = () => {
180:   const [pressed, setPressed] = useState(false);
181:   const offset = 6;
182: 
183:   return (
184:     <Pressable
185:       onPressIn={() => setPressed(true)}
186:       onPressOut={() => setPressed(false)}
187:       style={{
188:         backgroundColor: '#FF3366',
189:         padding: 24,
190:         borderWidth: 3,
191:         borderColor: '#000',
192:         transform: [
193:           { translateX: pressed ? offset : 0 },
194:           { translateY: pressed ? offset : 0 }
195:         ],
196:         // iOS Hard Shadow
197:         shadowColor: '#000',
198:         shadowOffset: { width: pressed ? 0 : offset, height: pressed ? 0 : offset },
199:         shadowOpacity: pressed ? 0 : 1,
200:         shadowRadius: 0,
201:         // Android elevation cannot do 0-blur offset shadows natively
202:         // elevation: 0
203:       }}
204:     >
205:       <Text style={{ fontSize: 24, fontWeight: '900', color: '#000' }}>
206:         NEO-BRUTALISM
207:       </Text>
208:     </Pressable>
209:   );
210: };
211: ```
212: - **Android Limitation**: Standard `elevation` CANNOT create an unblurred, offset drop shadow. 
213: - **Solution**: To make this work on Android, you MUST use the `react-native-drop-shadow` library or fake it by rendering an identical black `<View>` absolutely positioned directly behind the main card.
214: 
215: ### Jetpack Compose
216: ```kotlin
217: @Composable
218: fun NeoCard() {
219:     var isPressed by remember { mutableStateOf(false) }
220:     val neoOffset = 6.dp
221:     
222:     // Compose Modifier.shadow() always blurs. 
223:     // To get a solid hard shadow, we use Modifier.drawBehind.
224:     Box(
225:         modifier = Modifier
226:             .padding(16.dp)
227:             .offset(
228:                 x = if (isPressed) neoOffset else 0.dp,
229:                 y = if (isPressed) neoOffset else 0.dp
230:             )
231:             .drawBehind {
232:                 if (!isPressed) {
233:                     drawRect(
234:                         color = Color.Black,
235:                         topLeft = Offset(neoOffset.toPx(), neoOffset.toPx()),
236:                         size = size
237:                     )
238:                 }
239:             }
240:             .background(Color(0xFFFF3366))
241:             .border(3.dp, Color.Black)
242:             .pointerInput(Unit) {
243:                 detectTapGestures(
244:                     onPress = {
245:                         isPressed = true
246:                         tryAwaitRelease()
247:                         isPressed = false
248:                     }
249:                 )
250:             }
251:             .padding(24.dp)
252:     ) {
253:         Column {
254:             Text("NEO-BRUTALISM",
255:                 fontSize = 24.sp, fontWeight = FontWeight.Black, color = Color.Black)
256:             Spacer(Modifier.height(16.dp))
257:             Text("Stark shadows, bright colors.",
258:                 fontSize = 16.sp, fontWeight = FontWeight.Bold, color = Color.Black)
259:         }
260:     }
261: }
262: ```
263: - **Compose Limitation**: Native `Modifier.shadow()` applies ambient blur which breaks the neo-brutalist aesthetic.
264: - Use `Modifier.drawBehind { drawRect(...) }` with an offset to manually draw the solid shadow block behind the container.
265: - Shift the container using `Modifier.offset` on press, while hiding the shadow layer.
266: 
267: ## Do's and Don'ts
268: - **DO**: Make the active/pressed state visually translate the button to cover its shadow, creating a physical "click" feel.
269: - **DON'T**: Use gradients or blurred shadows. The aesthetic relies entirely on flat, sharp vectors.
270: 
271: ## Limitations
272: - This is a styling reference and does not replace environment-specific validation, accessibility testing, or expert review.
273: - Ensure appropriate contrast ratios and responsive behaviors are verified separately.
````

## File: design-styles/guides/neumorphism/guide.md
````markdown
  1: ---
  2: name: neumorphism
  3: description: Web and App implementation guide for Neumorphism (Soft UI). Trigger when user wants soft shadows, extruded appearance, and light source simulation.
  4: date_added: "2026-06-17"
  5: risk: safe
  6: source: self
  7: source_type: self
  8: ---
  9: 
 10: > Internal guide of the `design-styles` master skill. Apply stylistic directives only within the selected aesthetic and requested deliverable; respect the master router’s accessibility, brand, and platform constraints.
 11: 
 12: 
 13: # Neumorphism (Soft UI)
 14: 
 15: > "Elements extruded from the background material itself, shaped by a singular, persistent light source."
 16: 
 17: 
 18: ## When to Use
 19: Use this sub-style when the user's request matches the aesthetic described above. This is a child reference of the `design-styles` skill and is not meant to be triggered directly.
 20: 
 21: ## Core Principles
 22: 1. **Unified Surface Color**: The background and the elements MUST share the exact same base color.
 23: 2. **Dual Shadows**: Elements are shaped by two shadows: a light shadow (highlight) on the side facing the light source, and a dark shadow on the opposite side.
 24: 3. **No Borders**: The shape is entirely defined by the shadows.
 25: 
 26: ## Visual DNA
 27: - **Colors**: Works best with mid-tone neutrals. **Desert Mirage**, **Earth-Grounded Elegance**, or **Sophisticated Neutral** are perfect. Avoid pure white or pure black (shadows/highlights won't show).
 28: - **Typography**: Soft, rounded sans-serifs (e.g., `Nunito`, `Quicksand`).
 29: - **Shapes**: Pill shapes, rounded rectangles. Sharp corners break the illusion of extruded material.
 30: 
 31: ## Web Implementation
 32: - The magic is entirely in `box-shadow` manipulating light and dark variants of the base color.
 33: - **CSS Example**:
 34: ```css
 35: :root {
 36:   --base-color: #E6E2DD; /* From Sophisticated Neutral */
 37:   --highlight: #ffffff;
 38:   --shadow: #c4c0bc;
 39: }
 40: 
 41: body {
 42:   background-color: var(--base-color);
 43: }
 44: 
 45: .neu-element {
 46:   background-color: var(--base-color);
 47:   border-radius: 20px;
 48:   /* Top-left highlight, Bottom-right shadow */
 49:   box-shadow:  9px 9px 18px var(--shadow),
 50:               -9px -9px 18px var(--highlight);
 51:   padding: 32px;
 52: }
 53: 
 54: .neu-pressed {
 55:   /* Inset shadows for pressed/active state */
 56:   border-radius: 20px;
 57:   background: var(--base-color);
 58:   box-shadow: inset 9px 9px 18px var(--shadow),
 59:               inset -9px -9px 18px var(--highlight);
 60: }
 61: ```
 62: 
 63: ## App Implementation
 64: 
 65: ### SwiftUI
 66: ```swift
 67: struct NeuCard: View {
 68:     let baseColor = Color(red: 0.90, green: 0.89, blue: 0.87) // #E6E2DD
 69:     
 70:     var body: some View {
 71:         VStack(spacing: 24) {
 72:             Text("Neumorphic Card")
 73:                 .font(.system(size: 20, weight: .semibold, design: .rounded))
 74:             
 75:             Text("Extruded from the surface itself.")
 76:                 .font(.system(size: 15, design: .rounded))
 77:                 .foregroundColor(.secondary)
 78:         }
 79:         .padding(32)
 80:         .background(baseColor)
 81:         .cornerRadius(20)
 82:         // Light shadow (top-left)
 83:         .shadow(color: Color.white.opacity(0.7), radius: 10, x: -8, y: -8)
 84:         // Dark shadow (bottom-right)
 85:         .shadow(color: Color.black.opacity(0.15), radius: 10, x: 8, y: 8)
 86:     }
 87: }
 88: 
 89: // Pressed / inset neumorphic button
 90: struct NeuButton: View {
 91:     @State private var isPressed = false
 92:     let baseColor = Color(red: 0.90, green: 0.89, blue: 0.87)
 93:     
 94:     var body: some View {
 95:         Button(action: {}) {
 96:             Text("Press Me")
 97:                 .font(.system(size: 16, weight: .semibold, design: .rounded))
 98:                 .foregroundColor(.primary)
 99:                 .padding(.horizontal, 32)
100:                 .padding(.vertical, 16)
101:         }
102:         .background(
103:             Group {
104:                 if isPressed {
105:                     // Inset effect using inner shadow (ZStack trick)
106:                     RoundedRectangle(cornerRadius: 16)
107:                         .fill(baseColor)
108:                         .overlay(
109:                             RoundedRectangle(cornerRadius: 16)
110:                                 .stroke(baseColor, lineWidth: 4)
111:                                 .shadow(color: Color.black.opacity(0.2), radius: 4, x: 4, y: 4)
112:                                 .clipShape(RoundedRectangle(cornerRadius: 16))
113:                         )
114:                         .overlay(
115:                             RoundedRectangle(cornerRadius: 16)
116:                                 .stroke(baseColor, lineWidth: 4)
117:                                 .shadow(color: Color.white.opacity(0.7), radius: 4, x: -4, y: -4)
118:                                 .clipShape(RoundedRectangle(cornerRadius: 16))
119:                         )
120:                 } else {
121:                     RoundedRectangle(cornerRadius: 16)
122:                         .fill(baseColor)
123:                         .shadow(color: Color.white.opacity(0.7), radius: 10, x: -8, y: -8)
124:                         .shadow(color: Color.black.opacity(0.15), radius: 10, x: 8, y: 8)
125:                 }
126:             }
127:         )
128:         .buttonStyle(.plain)
129:         .simultaneousGesture(
130:             DragGesture(minimumDistance: 0)
131:                 .onChanged { _ in isPressed = true }
132:                 .onEnded { _ in isPressed = false }
133:         )
134:     }
135: }
136: ```
137: - The key trick: two `.shadow()` modifiers — one white (top-left), one dark (bottom-right).
138: - Inner shadow (pressed state) requires a ZStack/overlay hack since SwiftUI doesn't have native `inset` shadows. Clip stroked shapes to simulate.
139: - The view's background color MUST match its parent's background exactly.
140: 
141: ### Flutter
142: ```dart
143: class NeuCard extends StatelessWidget {
144:   final Color baseColor = const Color(0xFFE6E2DD);
145:   
146:   @override
147:   Widget build(BuildContext context) {
148:     return Container(
149:       padding: const EdgeInsets.all(32),
150:       decoration: BoxDecoration(
151:         color: baseColor,
152:         borderRadius: BorderRadius.circular(20),
153:         boxShadow: [
154:           // Dark shadow (bottom-right)
155:           BoxShadow(
156:             color: Colors.black.withOpacity(0.15),
157:             offset: const Offset(8, 8),
158:             blurRadius: 16,
159:           ),
160:           // Light shadow (top-left)
161:           BoxShadow(
162:             color: Colors.white.withOpacity(0.7),
163:             offset: const Offset(-8, -8),
164:             blurRadius: 16,
165:           ),
166:         ],
167:       ),
168:       child: Column(
169:         children: [
170:           const Text('Neumorphic Card',
171:             style: TextStyle(fontSize: 20, fontWeight: FontWeight.w600)),
172:           const SizedBox(height: 16),
173:           Text('Extruded from the surface itself.',
174:             style: TextStyle(fontSize: 15, color: Colors.black54)),
175:         ],
176:       ),
177:     );
178:   }
179: }
180: ```
181: - **Inner shadows** (for pressed state) are NOT natively supported in Flutter's `BoxShadow`.
182: - Use the `flutter_inset_box_shadow` package OR fake it with a layered `Stack`: place a `Container` with a dark gradient overlay on top and a light gradient below.
183: - Set the `Scaffold` background to the SAME `baseColor` so elements look extruded.
184: 
185: ### React Native
186: ```jsx
187: const NeuCard = () => (
188:   <View style={{
189:     padding: 32,
190:     backgroundColor: '#E6E2DD',
191:     borderRadius: 20,
192:     // Light shadow (top-left) — iOS only supports one shadow
193:     shadowColor: '#FFFFFF',
194:     shadowOffset: { width: -8, height: -8 },
195:     shadowOpacity: 0.7,
196:     shadowRadius: 10,
197:     // Android — use elevation for basic shadow
198:     elevation: 8,
199:   }}>
200:     <Text style={{ fontSize: 20, fontWeight: '600' }}>Neumorphic Card</Text>
201:     <Text style={{ fontSize: 15, color: '#888', marginTop: 16 }}>
202:       Extruded from the surface itself.
203:     </Text>
204:   </View>
205: );
206: ```
207: - **Major limitation**: React Native only supports ONE shadow per view. True neumorphism requires TWO opposing shadows.
208: - **Workaround**: Use `react-native-shadow-2` or `react-native-neomorph-shadows` which provide multi-shadow support.
209: - Alternative: Wrap two nested `View`s — the outer one has the dark shadow, the inner one has the light shadow.
210: - Inner shadows for pressed states require SVG-based solutions or pre-rendered images.
211: 
212: ### Jetpack Compose
213: ```kotlin
214: @Composable
215: fun NeuCard() {
216:     val baseColor = Color(0xFFE6E2DD)
217:     
218:     Box(
219:         modifier = Modifier
220:             .padding(24.dp)
221:             .shadow(
222:                 elevation = 8.dp,
223:                 shape = RoundedCornerShape(20.dp),
224:                 ambientColor = Color.Black.copy(alpha = 0.15f),
225:                 spotColor = Color.Black.copy(alpha = 0.15f),
226:             )
227:             .background(baseColor, RoundedCornerShape(20.dp))
228:             .padding(32.dp)
229:     ) {
230:         Column {
231:             Text("Neumorphic Card",
232:                 fontSize = 20.sp, fontWeight = FontWeight.SemiBold)
233:             Spacer(Modifier.height(16.dp))
234:             Text("Extruded from the surface itself.",
235:                 fontSize = 15.sp, color = Color(0xFF888888))
236:         }
237:     }
238: }
239: ```
240: - **Compose limitation**: Like React Native, Compose `Modifier.shadow()` only supports a single directional shadow.
241: - For true dual-shadow neumorphism, use a custom `Modifier.drawBehind { }` with `drawIntoCanvas` to paint two separate shadow paths (one light, one dark).
242: - The `neumorphic-compose` library provides a pre-built `Modifier.neumorphic()` that handles both shadows.
243: - Set the `Scaffold` background to the same `baseColor` — this is non-negotiable.
244: 
245: ## Do's and Don'ts
246: - **DO**: Use inset shadows for "active" states (like pressed buttons or filled form fields).
247: - **DON'T**: Rely on Neumorphism for critical elements without secondary indicators. Contrast is inherently low, making it an accessibility nightmare if used improperly.
248: 
249: ## Limitations
250: - This is a styling reference and does not replace environment-specific validation, accessibility testing, or expert review.
251: - Ensure appropriate contrast ratios and responsive behaviors are verified separately.
````

## File: design-styles/guides/retro-design/guide.md
````markdown
  1: ---
  2: name: retro-design
  3: description: Web and App implementation guide for Retro Design (60s-80s). Trigger when user wants vintage aesthetics, warm muted colors, and nostalgic layouts.
  4: date_added: "2026-06-17"
  5: risk: safe
  6: source: self
  7: source_type: self
  8: ---
  9: 
 10: > Internal guide of the `design-styles` master skill. Apply stylistic directives only within the selected aesthetic and requested deliverable; respect the master router’s accessibility, brand, and platform constraints.
 11: 
 12: 
 13: # Retro Design
 14: 
 15: > "A warm, analog feeling. Nostalgia through muted tones, grain, and classic typography."
 16: 
 17: 
 18: ## Bundled texture assets
 19: 
 20: - [Noise texture](assets/noise-texture.png) — web grain overlay.
 21: - [Film grain](assets/film_grain.png) — analog texture for web and native examples.
 22: 
 23: Copy these assets into the target project before using the examples. CSS URLs are relative to the deployed stylesheet; React Native requires a module-relative asset path. For SwiftUI, add `film_grain` to the asset catalog; for Android, place it in the drawable resources; for Flutter, declare the asset in `pubspec.yaml`. Adjust paths to the project layout. Preserve original asset bytes.
 24: 
 25: ## When to Use
 26: Use this sub-style when the user's request matches the aesthetic described above. This is a child reference of the `design-styles` skill and is not meant to be triggered directly.
 27: 
 28: ## Core Principles
 29: 1. **Warm, Analog Color Palettes**: Colors look faded by the sun or printed on aged paper.
 30: 2. **Texture and Noise**: A slight grain overlay to simulate film or old print media.
 31: 3. **Classic Typography Pairings**: Heavy, groovy display fonts paired with typewriter or classic serif body copy.
 32: 
 33: ## Visual DNA
 34: - **Colors**: **Monochromatic Brown** or warm, faded palettes (mustard yellow, burnt orange, sage green, off-white).
 35: - **Typography**: Display fonts like `Cooper Black`, `Garamond`, or `Courier`.
 36: - **Styling**: Badges, stamps, wavy borders, and halftone patterns.
 37: 
 38: ## Web Implementation
 39: - Use CSS filters and background noise images to create texture.
 40: - **CSS Example**:
 41: ```css
 42: body {
 43:   background-color: #F4E8D1; /* Aged paper */
 44:   color: #3E2723; /* Deep brown ink */
 45:   font-family: 'Georgia', serif;
 46:   
 47:   /* Apply a subtle noise overlay using a pseudo-element or background image */
 48:   background-image: url('assets/noise-texture.png');
 49:   background-blend-mode: multiply;
 50: }
 51: 
 52: .retro-header {
 53:   font-family: 'Cooper Black', serif;
 54:   font-size: 4rem;
 55:   color: #D35400; /* Burnt orange */
 56:   text-shadow: 2px 2px 0px #F1C40F; /* Mustard yellow drop shadow */
 57:   letter-spacing: -1px;
 58: }
 59: 
 60: .retro-card {
 61:   background-color: #FFF3E0;
 62:   border: 2px solid #3E2723;
 63:   border-radius: 12px;
 64:   padding: 24px;
 65:   
 66:   /* Vintage offset shadow */
 67:   box-shadow: 8px 8px 0px #795548;
 68: }
 69: 
 70: .retro-badge {
 71:   display: inline-block;
 72:   background-color: #E74C3C;
 73:   color: #F4E8D1;
 74:   font-family: monospace;
 75:   font-weight: bold;
 76:   padding: 8px 16px;
 77:   border-radius: 50%; /* Make it look like a sticker */
 78:   transform: rotate(-10deg);
 79: }
 80: ```
 81: 
 82: ## App Implementation
 83: 
 84: ### SwiftUI
 85: ```swift
 86: struct RetroCard: View {
 87:     let paperColor = Color(red: 0.96, green: 0.91, blue: 0.82) // #F4E8D1
 88:     let inkColor = Color(red: 0.24, green: 0.15, blue: 0.14) // #3E2723
 89:     
 90:     var body: some View {
 91:         ZStack {
 92:             paperColor.ignoresSafeArea()
 93:             
 94:             // Optional: Noise texture
 95:             Image("film_grain")
 96:                 .resizable()
 97:                 .blendMode(.multiply)
 98:                 .opacity(0.3)
 99:                 .ignoresSafeArea()
100:             
101:             VStack(alignment: .leading, spacing: 24) {
102:                 Text("RETRO DESIGN")
103:                     .font(.custom("Cooper Black", size: 36))
104:                     .foregroundColor(Color(red: 0.83, green: 0.33, blue: 0.0)) // #D35400
105:                     .shadow(color: Color(red: 0.95, green: 0.77, blue: 0.06), radius: 0, x: 2, y: 2)
106:                 
107:                 Text("Analog warmth and classic typography.")
108:                     .font(.custom("Georgia", size: 18))
109:                     .foregroundColor(inkColor)
110:             }
111:             .padding(32)
112:             .background(Color(red: 1.0, green: 0.95, blue: 0.88))
113:             .cornerRadius(12)
114:             .overlay(
115:                 RoundedRectangle(cornerRadius: 12)
116:                     .stroke(inkColor, lineWidth: 2)
117:             )
118:             // Vintage solid offset shadow
119:             .shadow(color: Color(red: 0.47, green: 0.33, blue: 0.28), radius: 0, x: 8, y: 8)
120:         }
121:     }
122: }
123: ```
124: - A grain texture image can be overlaid using `.blendMode(.multiply)`. Be aware of memory usage with full-screen textures.
125: - Use `.shadow(radius: 0)` to create the hard offset shadows typical of 70s print media.
126: - Custom fonts like Cooper Black are absolutely required.
127: 
128: ### Flutter
129: ```dart
130: class RetroCard extends StatelessWidget {
131:   final Color paperColor = const Color(0xFFF4E8D1);
132:   final Color inkColor = const Color(0xFF3E2723);
133: 
134:   @override
135:   Widget build(BuildContext context) {
136:     return Container(
137:       color: paperColor,
138:       child: Stack(
139:         fit: StackFit.expand,
140:         children: [
141:           // Noise texture
142:           Opacity(
143:             opacity: 0.3,
144:             child: Image.asset('assets/film_grain.png', 
145:               fit: BoxFit.cover, 
146:               colorBlendMode: BlendMode.multiply),
147:           ),
148:           Center(
149:             child: Container(
150:               padding: const EdgeInsets.all(32),
151:               decoration: BoxDecoration(
152:                 color: const Color(0xFFFFF3E0),
153:                 borderRadius: BorderRadius.circular(12),
154:                 border: Border.all(color: inkColor, width: 2),
155:                 boxShadow: const [
156:                   BoxShadow(
157:                     color: Color(0xFF795548),
158:                     blurRadius: 0, // Hard offset shadow
159:                     offset: Offset(8, 8),
160:                   ),
161:                 ],
162:               ),
163:               child: Column(
164:                 mainAxisSize: MainAxisSize.min,
165:                 crossAxisAlignment: CrossAxisAlignment.start,
166:                 children: [
167:                   const Text('RETRO DESIGN',
168:                     style: TextStyle(
169:                       fontFamily: 'Cooper',
170:                       fontSize: 36,
171:                       color: Color(0xFFD35400),
172:                       shadows: [Shadow(color: Color(0xFFF1C40F), offset: Offset(2, 2))],
173:                     )),
174:                   const SizedBox(height: 24),
175:                   Text('Analog warmth and classic typography.',
176:                     style: TextStyle(fontFamily: 'Georgia', fontSize: 18, color: inkColor)),
177:                 ],
178:               ),
179:             ),
180:           ),
181:         ],
182:       ),
183:     );
184:   }
185: }
186: ```
187: - Wrap backgrounds in a `Stack` to place a semi-transparent film grain asset over the solid color.
188: - Drop shadows for text and containers must have `blurRadius: 0` to emulate offset misregistered ink prints.
189: 
190: ### React Native
191: ```jsx
192: const RetroCard = () => {
193:   return (
194:     <ImageBackground 
195:       source={require('./assets/film_grain.png')}
196:       style={{ flex: 1, backgroundColor: '#F4E8D1', padding: 24, justifyContent: 'center' }}
197:       imageStyle={{ opacity: 0.3, tintColor: '#3E2723' }}
198:     >
199:       <View style={{
200:         backgroundColor: '#FFF3E0',
201:         padding: 32,
202:         borderRadius: 12,
203:         borderWidth: 2,
204:         borderColor: '#3E2723',
205:         // Hard drop shadow
206:         shadowColor: '#795548',
207:         shadowOffset: { width: 8, height: 8 },
208:         shadowOpacity: 1,
209:         shadowRadius: 0,
210:         elevation: 8, // Fallback for Android, though it blurs
211:       }}>
212:         <Text style={{
213:           fontFamily: 'CooperBlack',
214:           fontSize: 36,
215:           color: '#D35400',
216:           textShadowColor: '#F1C40F',
217:           textShadowOffset: { width: 2, height: 2 },
218:           textShadowRadius: 0,
219:           marginBottom: 24
220:         }}>
221:           RETRO DESIGN
222:         </Text>
223:         <Text style={{ fontFamily: 'Georgia', fontSize: 18, color: '#3E2723' }}>
224:           Analog warmth and classic typography.
225:         </Text>
226:       </View>
227:     </ImageBackground>
228:   );
229: };
230: ```
231: - Use `ImageBackground` on the root view for the grain.
232: - Android's `elevation` cannot do unblurred offset shadows natively. Use `react-native-drop-shadow` for perfect retro shadows on Android.
233: 
234: ### Jetpack Compose
235: ```kotlin
236: @Composable
237: fun RetroCard() {
238:     val inkColor = Color(0xFF3E2723)
239:     
240:     Box(modifier = Modifier.fillMaxSize().background(Color(0xFFF4E8D1))) {
241:         // Noise Texture Overlay
242:         Image(
243:             painter = painterResource(id = R.drawable.film_grain),
244:             contentDescription = null,
245:             contentScale = ContentScale.Crop,
246:             modifier = Modifier.matchParentSize().alpha(0.3f),
247:             colorFilter = ColorFilter.tint(Color.Black, BlendMode.Multiply)
248:         )
249:         
250:         Box(
251:             modifier = Modifier
252:                 .align(Alignment.Center)
253:                 .padding(24.dp)
254:                 // Fake hard shadow in compose by drawing behind
255:                 .drawBehind {
256:                     drawRoundRect(
257:                         color = Color(0xFF795548),
258:                         topLeft = Offset(8.dp.toPx(), 8.dp.toPx()),
259:                         size = size,
260:                         cornerRadius = CornerRadius(12.dp.toPx())
261:                     )
262:                 }
263:                 .background(Color(0xFFFFF3E0), RoundedCornerShape(12.dp))
264:                 .border(2.dp, inkColor, RoundedCornerShape(12.dp))
265:                 .padding(32.dp)
266:         ) {
267:             Column {
268:                 Text("RETRO DESIGN",
269:                     fontFamily = FontFamily(Font(R.font.cooper_black)),
270:                     fontSize = 36.sp,
271:                     color = Color(0xFFD35400),
272:                     style = TextStyle(shadow = Shadow(Color(0xFFF1C40F), Offset(4f, 4f), 0f))
273:                 )
274:                 Spacer(Modifier.height(24.dp))
275:                 Text("Analog warmth and classic typography.",
276:                     fontFamily = FontFamily.Serif,
277:                     fontSize = 18.sp,
278:                     color = inkColor)
279:             }
280:         }
281:     }
282: }
283: ```
284: - Native `Modifier.shadow` creates soft blurs. Use `Modifier.drawBehind` to draw an offset `drawRoundRect` for the hard retro shadow block.
285: - Text shadows support hard offsets perfectly via `Shadow(color, offset, blurRadius = 0f)`.
286: 
287: ## Do's and Don'ts
288: - **DO**: Use slightly off-white backgrounds (cream, beige) instead of pure `#FFFFFF` to simulate aged paper.
289: - **DON'T**: Use sleek, modern geometric sans-serifs or tech-focused neon colors.
290: 
291: ## Limitations
292: - This is a styling reference and does not replace environment-specific validation, accessibility testing, or expert review.
293: - Ensure appropriate contrast ratios and responsive behaviors are verified separately.
````

## File: design-styles/guides/retro-futurism/guide.md
````markdown
  1: ---
  2: name: retro-futurism
  3: description: Web and App implementation guide for Retro Futurism. Trigger when user wants vintage future concepts, 1950s space age aesthetics, or atompunk vibes.
  4: date_added: "2026-06-17"
  5: risk: safe
  6: source: self
  7: source_type: self
  8: ---
  9: 
 10: > Internal guide of the `design-styles` master skill. Apply stylistic directives only within the selected aesthetic and requested deliverable; respect the master router’s accessibility, brand, and platform constraints.
 11: 
 12: 
 13: # Retro Futurism
 14: 
 15: > "The future as imagined in the 1950s and 60s. Rockets, atoms, and sleek, aerodynamic chrome."
 16: 
 17: 
 18: ## When to Use
 19: Use this sub-style when the user's request matches the aesthetic described above. This is a child reference of the `design-styles` skill and is not meant to be triggered directly.
 20: 
 21: ## Core Principles
 22: 1. **Aerodynamic Shapes**: Lots of sweeping curves, teardrop shapes, and swooping lines. Nothing is a perfect square.
 23: 2. **Space-Age Motifs**: Stars, atoms, orbits, and fins (like a 1950s Cadillac).
 24: 3. **Mid-Century Colors mixed with Chrome**: Classic 50s pastels paired with shiny, reflective metals.
 25: 
 26: ## Visual DNA
 27: - **Colors**: Turquoise (`#40E0D0`), Atomic Tangerine (`#FF9966`), Mint Green (`#98FF98`), paired with Silver/Chrome and deep Space Black.
 28: - **Typography**: Googie architecture fonts, bold cursive scripts, or clean mid-century geometric sans-serifs (like `Futura`).
 29: - **Styling**: Sleek bezels, dramatic drop shadows, and offset overlapping shapes.
 30: 
 31: ## Web Implementation
 32: - **CSS Example**:
 33: ```css
 34: body {
 35:   background-color: #FDF5E6; /* Old paper / cream */
 36:   color: #2F4F4F;
 37:   font-family: 'Futura', 'Trebuchet MS', sans-serif;
 38:   overflow-x: hidden;
 39: }
 40: 
 41: /* Googie-style sweeping background element */
 42: .retro-future-swoop {
 43:   position: absolute;
 44:   top: 0; right: -10%;
 45:   width: 120%; height: 300px;
 46:   background-color: #40E0D0; /* Turquoise */
 47:   border-radius: 0 0 50% 50%;
 48:   transform: rotate(-5deg);
 49:   z-index: -1;
 50:   border-bottom: 8px solid #FF9966; /* Atomic tangerine stripe */
 51: }
 52: 
 53: .atompunk-card {
 54:   background-color: #fff;
 55:   border: 4px solid #Silver;
 56:   border-radius: 40px 10px 40px 10px; /* Sweeping, aerodynamic corners */
 57:   padding: 32px;
 58:   box-shadow: 15px 15px 0px rgba(0,0,0,0.1);
 59:   position: relative;
 60: }
 61: 
 62: /* Classic starburst motif */
 63: .starburst {
 64:   position: absolute;
 65:   top: -20px; left: -20px;
 66:   width: 40px; height: 40px;
 67:   background-color: #FF9966;
 68:   clip-path: polygon(50% 0%, 61% 35%, 98% 35%, 68% 57%, 79% 91%, 50% 70%, 21% 91%, 32% 57%, 2% 35%, 39% 35%);
 69: }
 70: ```
 71: 
 72: ## App Implementation
 73: 
 74: ### SwiftUI
 75: ```swift
 76: struct AtompunkShape: Shape {
 77:     func path(in rect: CGRect) -> Path {
 78:         var path = Path()
 79:         // Sweeping aerodynamic curves (large radius top-left, bottom-right)
 80:         path.addRoundedRect(
 81:             in: rect,
 82:             cornerSize: CGSize(width: 40, height: 40),
 83:             style: .continuous
 84:         )
 85:         // To be perfectly authentic, use Path to draw teardrop curves
 86:         return path
 87:     }
 88: }
 89: 
 90: struct RetroFutureCard: View {
 91:     var body: some View {
 92:         VStack(alignment: .leading, spacing: 16) {
 93:             Text("ATOMPUNK")
 94:                 .font(.custom("Futura", size: 28))
 95:                 .fontWeight(.bold)
 96:                 .foregroundColor(Color(red: 0.18, green: 0.31, blue: 0.31))
 97:             
 98:             Text("Sleek chrome and sweeping curves.")
 99:                 .font(.custom("Futura", size: 16))
100:         }
101:         .padding(32)
102:         .background(Color.white)
103:         // Asymmetric corners: large top-left/bottom-right, small top-right/bottom-left
104:         .cornerRadius(40, corners: [.topLeft, .bottomRight])
105:         .cornerRadius(10, corners: [.topRight, .bottomLeft])
106:         .overlay(
107:             // Chrome-like border
108:             RoundedRectangle(cornerRadius: 10) // Simplified overlay for demo
109:                 .stroke(
110:                     LinearGradient(colors: [.gray, .white, .gray], startPoint: .top, endPoint: .bottom),
111:                     lineWidth: 4
112:                 )
113:         )
114:         .shadow(color: .black.opacity(0.1), radius: 0, x: 15, y: 15)
115:     }
116: }
117: // Note: Asymmetric corners require a custom ViewModifier in SwiftUI.
118: ```
119: - Rely on asymmetrical corner radii to create the aerodynamic, teardrop aesthetic.
120: - Metallic/Chrome borders are faked by using a `LinearGradient` of grays and whites.
121: 
122: ### Flutter
123: ```dart
124: class RetroFutureCard extends StatelessWidget {
125:   @override
126:   Widget build(BuildContext context) {
127:     return Container(
128:       padding: const EdgeInsets.all(32),
129:       decoration: BoxDecoration(
130:         color: Colors.white,
131:         // Asymmetric "aerodynamic" shape
132:         borderRadius: const BorderRadius.only(
133:           topLeft: Radius.circular(40),
134:           bottomRight: Radius.circular(40),
135:           topRight: Radius.circular(10),
136:           bottomLeft: Radius.circular(10),
137:         ),
138:         // Chrome border simulation
139:         border: Border.all(
140:           width: 4,
141:           color: Colors.transparent, // Requires custom painter for gradient border
142:         ),
143:         boxShadow: [
144:           BoxShadow(
145:             color: Colors.black.withOpacity(0.1),
146:             offset: const Offset(15, 15),
147:             blurRadius: 0, // Hard shadow
148:           ),
149:         ],
150:       ),
151:       child: Column(
152:         crossAxisAlignment: CrossAxisAlignment.start,
153:         mainAxisSize: MainAxisSize.min,
154:         children: const [
155:           Text('ATOMPUNK',
156:             style: TextStyle(fontFamily: 'Futura', fontSize: 28, fontWeight: FontWeight.bold, color: Color(0xFF2F4F4F))),
157:           SizedBox(height: 16),
158:           Text('Sleek chrome and sweeping curves.',
159:             style: TextStyle(fontFamily: 'Futura', fontSize: 16)),
160:         ],
161:       ),
162:     );
163:   }
164: }
165: ```
166: - Flutter handles asymmetric corners natively via `BorderRadius.only()`.
167: - Gradient borders (for chrome) require a `CustomPaint` or wrapping the container in another container with a gradient background and padding.
168: 
169: ### React Native
170: ```jsx
171: const RetroFutureCard = () => {
172:   return (
173:     <View style={{
174:       backgroundColor: '#FFF',
175:       padding: 32,
176:       // Asymmetric aerodynamic corners
177:       borderTopLeftRadius: 40,
178:       borderBottomRightRadius: 40,
179:       borderTopRightRadius: 10,
180:       borderBottomLeftRadius: 10,
181:       
182:       borderWidth: 4,
183:       borderColor: '#C0C0C0', // Solid silver fallback for chrome
184:       
185:       // Offset hard shadow
186:       shadowColor: '#000',
187:       shadowOffset: { width: 15, height: 15 },
188:       shadowOpacity: 0.1,
189:       shadowRadius: 0,
190:       elevation: 5,
191:     }}>
192:       <Text style={{ fontFamily: 'Futura', fontSize: 28, fontWeight: 'bold', color: '#2F4F4F' }}>
193:         ATOMPUNK
194:       </Text>
195:       <Text style={{ fontFamily: 'Futura', fontSize: 16, marginTop: 16 }}>
196:         Sleek chrome and sweeping curves.
197:       </Text>
198:     </View>
199:   );
200: };
201: ```
202: - React Native natively supports `borderTopLeftRadius` style independent props, making the aerodynamic shapes trivial.
203: - Complex geometric backgrounds (like starbursts) should definitely be SVG components imported via `react-native-svg`.
204: 
205: ### Jetpack Compose
206: ```kotlin
207: @Composable
208: fun RetroFutureCard() {
209:     Box(
210:         modifier = Modifier
211:             .padding(24.dp)
212:             // Fake hard shadow
213:             .drawBehind {
214:                 drawRoundRect(
215:                     color = Color.Black.copy(alpha = 0.1f),
216:                     topLeft = Offset(15.dp.toPx(), 15.dp.toPx()),
217:                     size = size,
218:                     cornerRadius = CornerRadius(40.dp.toPx(), 10.dp.toPx()) // Simplification
219:                 )
220:             }
221:             .background(
222:                 color = Color.White,
223:                 // Aerodynamic asymmetric corners
224:                 shape = RoundedCornerShape(
225:                     topStart = 40.dp,
226:                     topEnd = 10.dp,
227:                     bottomEnd = 40.dp,
228:                     bottomStart = 10.dp
229:                 )
230:             )
231:             .border(
232:                 width = 4.dp,
233:                 brush = Brush.verticalGradient(listOf(Color.LightGray, Color.White, Color.LightGray)),
234:                 shape = RoundedCornerShape(
235:                     topStart = 40.dp,
236:                     topEnd = 10.dp,
237:                     bottomEnd = 40.dp,
238:                     bottomStart = 10.dp
239:                 )
240:             )
241:             .padding(32.dp)
242:     ) {
243:         Column {
244:             Text("ATOMPUNK",
245:                 fontFamily = FontFamily.SansSerif, // Replace with Futura
246:                 fontSize = 28.sp, fontWeight = FontWeight.Bold, color = Color(0xFF2F4F4F))
247:             Spacer(Modifier.height(16.dp))
248:             Text("Sleek chrome and sweeping curves.", fontSize = 16.sp)
249:         }
250:     }
251: }
252: ```
253: - Use `RoundedCornerShape(topStart, topEnd, bottomEnd, bottomStart)` to create the atompunk aesthetic.
254: - The `Modifier.border` takes a `Brush` natively, making the metallic chrome gradient incredibly easy to achieve compared to other frameworks.
255: 
256: ## Do's and Don'ts
257: - **DO**: Use strict `Futura` or `Century Gothic` for a very authentic mid-century feel.
258: - **DON'T**: Make the UI look dirty or distressed (that's standard retro or steampunk). Retro-futurism is clean, optimistic, and shiny.
259: 
260: ## Limitations
261: - This is a styling reference and does not replace environment-specific validation, accessibility testing, or expert review.
262: - Ensure appropriate contrast ratios and responsive behaviors are verified separately.
````

## File: design-styles/guides/skeuomorphism/guide.md
````markdown
  1: ---
  2: name: skeuomorphism
  3: description: Web and App implementation guide for Skeuomorphism. Trigger when user wants UI to mimic real-world objects, realistic textures, or physical metaphors.
  4: date_added: "2026-06-17"
  5: risk: safe
  6: source: self
  7: source_type: self
  8: ---
  9: 
 10: > Internal guide of the `design-styles` master skill. Apply stylistic directives only within the selected aesthetic and requested deliverable; respect the master router’s accessibility, brand, and platform constraints.
 11: 
 12: 
 13: # Skeuomorphism
 14: 
 15: > "Digital interfaces that look and behave like their physical counterparts."
 16: 
 17: 
 18: ## When to Use
 19: Use this sub-style when the user's request matches the aesthetic described above. This is a child reference of the `design-styles` skill and is not meant to be triggered directly.
 20: 
 21: ## Core Principles
 22: 1. **Realistic Textures**: Leather, brushed metal, wood grain, paper. The UI should feel like a physical object you can touch.
 23: 2. **Physical Lighting & Depth**: Intense attention to specular highlights, drop shadows, inner shadows, bevels, and ambient occlusion.
 24: 3. **Real-world Metaphors**: Switches that look like hardware toggles, dials with physical notches, notepads with binding rings.
 25: 
 26: ## Visual DNA
 27: - **Colors**: Highly dependent on the material being simulated. For rich, classic skeuomorphism, use the **Industrial Chic** (for metal/hardware) or **Monochromatic Brown** (for wood/leather) palettes.
 28: - **Typography**: Fonts that match the physical object (e.g., typewriter fonts for paper, LCD fonts for digital screens, embossed sans-serifs for hardware buttons).
 29: - **Details**: Screws, stitching, glare, and gradients are your primary tools.
 30: 
 31: ## Web Implementation
 32: - Heavy use of layered background images (textures), complex gradients, and multiple box-shadows.
 33: - **CSS Example**:
 34: ```css
 35: .skeuo-button {
 36:   /* Brushed metal effect */
 37:   background: linear-gradient(180deg, #e0e0e0 0%, #a0a0a0 100%),
 38:               url('brushed-metal-texture.png');
 39:   background-blend-mode: overlay;
 40:   
 41:   border: 1px solid #7a7a7a;
 42:   border-radius: 50%;
 43:   width: 80px;
 44:   height: 80px;
 45:   
 46:   /* Bevel, inner highlight, and drop shadow */
 47:   box-shadow: 
 48:     inset 0 2px 4px rgba(255,255,255,0.8), /* Top highlight */
 49:     inset 0 -2px 4px rgba(0,0,0,0.4),      /* Bottom shading */
 50:     0 4px 6px rgba(0,0,0,0.5),             /* Drop shadow */
 51:     0 1px 1px rgba(0,0,0,0.2);
 52: }
 53: 
 54: .skeuo-button:active {
 55:   /* Pressing the physical button */
 56:   box-shadow: 
 57:     inset 0 4px 8px rgba(0,0,0,0.6),
 58:     inset 0 -1px 2px rgba(255,255,255,0.4),
 59:     0 1px 1px rgba(0,0,0,0.2);
 60:   transform: translateY(2px);
 61: }
 62: ```
 63: 
 64: ## App Implementation
 65: 
 66: ### SwiftUI
 67: ```swift
 68: struct SkeuoButton: View {
 69:     @State private var isPressed = false
 70:     
 71:     var body: some View {
 72:         Button(action: {}) {
 73:             Text("POWER")
 74:                 .font(.system(size: 14, weight: .bold))
 75:                 .foregroundColor(.white)
 76:                 .textCase(.uppercase)
 77:         }
 78:         .frame(width: 80, height: 80)
 79:         .background(
 80:             ZStack {
 81:                 // Brushed metal base
 82:                 Circle()
 83:                     .fill(
 84:                         LinearGradient(
 85:                             colors: [Color(white: 0.88), Color(white: 0.63)],
 86:                             startPoint: .top,
 87:                             endPoint: .bottom
 88:                         )
 89:                     )
 90:                 // Inner highlight (top bevel)
 91:                 Circle()
 92:                     .stroke(
 93:                         LinearGradient(
 94:                             colors: [.white.opacity(0.8), .clear],
 95:                             startPoint: .top,
 96:                             endPoint: .center
 97:                         ),
 98:                         lineWidth: 2
 99:                     )
100:                     .padding(1)
101:             }
102:         )
103:         .clipShape(Circle())
104:         // Outer bezel ring
105:         .overlay(Circle().stroke(Color(white: 0.5), lineWidth: 1))
106:         // Physical drop shadow
107:         .shadow(color: .black.opacity(isPressed ? 0.2 : 0.5), radius: isPressed ? 2 : 6,
108:                 x: 0, y: isPressed ? 1 : 4)
109:         .scaleEffect(isPressed ? 0.96 : 1.0)
110:         .animation(.easeOut(duration: 0.1), value: isPressed)
111:         .simultaneousGesture(
112:             DragGesture(minimumDistance: 0)
113:                 .onChanged { _ in isPressed = true }
114:                 .onEnded { _ in isPressed = false }
115:         )
116:     }
117: }
118: ```
119: - Stack multiple shapes (`Circle`, `RoundedRectangle`) with different gradients to build up realistic depth.
120: - Use `.overlay()` with stroked shapes for highlight bezels along the edges.
121: - The pressed state should reduce shadow AND scale — simulating a physical push.
122: 
123: ### Flutter
124: ```dart
125: class SkeuoButton extends StatefulWidget {
126:   @override
127:   State<SkeuoButton> createState() => _SkeuoButtonState();
128: }
129: 
130: class _SkeuoButtonState extends State<SkeuoButton> {
131:   bool _isPressed = false;
132: 
133:   @override
134:   Widget build(BuildContext context) {
135:     return GestureDetector(
136:       onTapDown: (_) => setState(() => _isPressed = true),
137:       onTapUp: (_) => setState(() => _isPressed = false),
138:       onTapCancel: () => setState(() => _isPressed = false),
139:       child: AnimatedContainer(
140:         duration: const Duration(milliseconds: 100),
141:         width: 80,
142:         height: 80,
143:         decoration: BoxDecoration(
144:           shape: BoxShape.circle,
145:           // Brushed metal gradient
146:           gradient: LinearGradient(
147:             colors: [Colors.grey[300]!, Colors.grey[600]!],
148:             begin: Alignment.topCenter,
149:             end: Alignment.bottomCenter,
150:           ),
151:           border: Border.all(color: Colors.grey[500]!, width: 1),
152:           boxShadow: [
153:             // Outer drop shadow
154:             BoxShadow(
155:               color: Colors.black.withOpacity(_isPressed ? 0.2 : 0.5),
156:               blurRadius: _isPressed ? 4 : 12,
157:               offset: Offset(0, _isPressed ? 2 : 6),
158:             ),
159:             // Inner top highlight (faked with a light inset)
160:             BoxShadow(
161:               color: Colors.white.withOpacity(0.6),
162:               blurRadius: 1,
163:               offset: const Offset(0, -1),
164:               spreadRadius: -1,
165:             ),
166:           ],
167:         ),
168:         transform: Matrix4.identity()..scale(_isPressed ? 0.96 : 1.0),
169:         alignment: Alignment.center,
170:         child: const Text('POWER',
171:           style: TextStyle(color: Colors.white, fontWeight: FontWeight.bold,
172:             fontSize: 14, shadows: [
173:               Shadow(color: Colors.black54, offset: Offset(0, 1), blurRadius: 2),
174:             ])),
175:       ),
176:     );
177:   }
178: }
179: ```
180: - Use `AnimatedContainer` for smooth press transitions. Adjust `boxShadow`, `transform`, and gradient on tap.
181: - Layer `BoxShadow` entries: one for the outer drop shadow, one for the inner top-edge highlight.
182: - For complex textures (leather, wood), use `DecorationImage` with an asset file inside `BoxDecoration`.
183: 
184: ### React Native
185: ```jsx
186: const SkeuoButton = () => {
187:   const [pressed, setPressed] = useState(false);
188:   
189:   return (
190:     <Pressable
191:       onPressIn={() => setPressed(true)}
192:       onPressOut={() => setPressed(false)}
193:       style={{
194:         width: 80,
195:         height: 80,
196:         borderRadius: 40,
197:         alignItems: 'center',
198:         justifyContent: 'center',
199:         // Metal gradient must be done via an image or LinearGradient component
200:         backgroundColor: '#A0A0A0',
201:         borderWidth: 1,
202:         borderColor: '#7A7A7A',
203:         // Shadow changes on press
204:         shadowColor: '#000',
205:         shadowOffset: { width: 0, height: pressed ? 1 : 4 },
206:         shadowOpacity: pressed ? 0.2 : 0.5,
207:         shadowRadius: pressed ? 2 : 6,
208:         elevation: pressed ? 2 : 8,
209:         transform: [{ scale: pressed ? 0.96 : 1 }],
210:       }}
211:     >
212:       <Text style={{
213:         color: '#FFF',
214:         fontWeight: '700',
215:         fontSize: 14,
216:         textShadowColor: 'rgba(0,0,0,0.5)',
217:         textShadowOffset: { width: 0, height: 1 },
218:         textShadowRadius: 2,
219:       }}>
220:         POWER
221:       </Text>
222:     </Pressable>
223:   );
224: };
225: ```
226: - For realistic textures, use `ImageBackground` with exported texture assets (leather.png, brushed-metal.png).
227: - Use `Pressable` with `onPressIn`/`onPressOut` to animate shadow depth, scale, and opacity changes.
228: - Complex gradient bevels require `react-native-linear-gradient` or `expo-linear-gradient`.
229: 
230: ### Jetpack Compose
231: ```kotlin
232: @Composable
233: fun SkeuoButton() {
234:     var isPressed by remember { mutableStateOf(false) }
235:     val scale by animateFloatAsState(if (isPressed) 0.96f else 1f)
236:     val elevation by animateDpAsState(if (isPressed) 2.dp else 8.dp)
237:     
238:     Box(
239:         modifier = Modifier
240:             .size(80.dp)
241:             .graphicsLayer { scaleX = scale; scaleY = scale }
242:             .shadow(elevation, CircleShape)
243:             .clip(CircleShape)
244:             .background(
245:                 Brush.verticalGradient(
246:                     colors = listOf(Color(0xFFE0E0E0), Color(0xFFA0A0A0))
247:                 )
248:             )
249:             .border(1.dp, Color(0xFF7A7A7A), CircleShape)
250:             .pointerInput(Unit) {
251:                 detectTapGestures(
252:                     onPress = {
253:                         isPressed = true
254:                         tryAwaitRelease()
255:                         isPressed = false
256:                     }
257:                 )
258:             },
259:         contentAlignment = Alignment.Center,
260:     ) {
261:         Text("POWER",
262:             color = Color.White,
263:             fontWeight = FontWeight.Bold,
264:             fontSize = 14.sp,
265:             style = TextStyle(shadow = Shadow(
266:                 color = Color.Black.copy(alpha = 0.5f),
267:                 offset = Offset(0f, 2f),
268:                 blurRadius = 4f,
269:             )))
270:     }
271: }
272: ```
273: - Use `Brush.verticalGradient()` for metallic surfaces and `Modifier.border()` with `CircleShape` for bezels.
274: - Animate `shadow` elevation and `graphicsLayer { scaleX/scaleY }` on press for realistic physical push.
275: - For textures, use `Modifier.paint(painterResource(R.drawable.brushed_metal))` as a background.
276: 
277: ## Do's and Don'ts
278: - **DO**: Ensure the metaphor makes sense for the user's task.
279: - **DON'T**: Overuse it to the point of clutter. Keep the interactive elements highly realistic, but let the structural layout remain clean.
280: 
281: ## Limitations
282: - This is a styling reference and does not replace environment-specific validation, accessibility testing, or expert review.
283: - Ensure appropriate contrast ratios and responsive behaviors are verified separately.
````

## File: design-styles/references/theming-architecture.md
````markdown
  1: # Theming Architecture
  2: 
  3: ## Overview
  4: 
  5: A robust theming system enables applications to support multiple visual appearances (light/dark modes, brand themes) while maintaining consistency and developer experience.
  6: 
  7: ## CSS Custom Properties Architecture
  8: 
  9: ### Base Setup
 10: 
 11: ```css
 12: /* 1. Define the token contract */
 13: :root {
 14:   /* Color scheme */
 15:   color-scheme: light dark;
 16: 
 17:   /* Base tokens that don't change */
 18:   --font-sans: Inter, system-ui, sans-serif;
 19:   --font-mono: "JetBrains Mono", monospace;
 20: 
 21:   /* Animation tokens */
 22:   --duration-fast: 150ms;
 23:   --duration-normal: 250ms;
 24:   --duration-slow: 400ms;
 25:   --ease-default: cubic-bezier(0.4, 0, 0.2, 1);
 26: 
 27:   /* Z-index scale */
 28:   --z-dropdown: 100;
 29:   --z-sticky: 200;
 30:   --z-modal: 300;
 31:   --z-popover: 400;
 32:   --z-tooltip: 500;
 33: }
 34: 
 35: /* 2. Light theme (default) */
 36: :root,
 37: [data-theme="light"] {
 38:   --color-bg: #ffffff;
 39:   --color-bg-subtle: #f8fafc;
 40:   --color-bg-muted: #f1f5f9;
 41:   --color-bg-emphasis: #0f172a;
 42: 
 43:   --color-text: #0f172a;
 44:   --color-text-muted: #475569;
 45:   --color-text-subtle: #94a3b8;
 46: 
 47:   --color-border: #e2e8f0;
 48:   --color-border-muted: #f1f5f9;
 49: 
 50:   --color-accent: #3b82f6;
 51:   --color-accent-hover: #2563eb;
 52:   --color-accent-muted: #dbeafe;
 53: 
 54:   --shadow-sm: 0 1px 2px 0 rgb(0 0 0 / 0.05);
 55:   --shadow-md: 0 4px 6px -1px rgb(0 0 0 / 0.1);
 56:   --shadow-lg: 0 10px 15px -3px rgb(0 0 0 / 0.1);
 57: }
 58: 
 59: /* 3. Dark theme */
 60: [data-theme="dark"] {
 61:   --color-bg: #0f172a;
 62:   --color-bg-subtle: #1e293b;
 63:   --color-bg-muted: #334155;
 64:   --color-bg-emphasis: #f8fafc;
 65: 
 66:   --color-text: #f8fafc;
 67:   --color-text-muted: #94a3b8;
 68:   --color-text-subtle: #64748b;
 69: 
 70:   --color-border: #334155;
 71:   --color-border-muted: #1e293b;
 72: 
 73:   --color-accent: #60a5fa;
 74:   --color-accent-hover: #93c5fd;
 75:   --color-accent-muted: #1e3a5f;
 76: 
 77:   --shadow-sm: 0 1px 2px 0 rgb(0 0 0 / 0.3);
 78:   --shadow-md: 0 4px 6px -1px rgb(0 0 0 / 0.4);
 79:   --shadow-lg: 0 10px 15px -3px rgb(0 0 0 / 0.5);
 80: }
 81: 
 82: /* 4. System preference detection */
 83: @media (prefers-color-scheme: dark) {
 84:   :root:not([data-theme="light"]) {
 85:     /* Inherit dark theme values */
 86:     --color-bg: #0f172a;
 87:     /* ... other dark values */
 88:   }
 89: }
 90: ```
 91: 
 92: ### Using Tokens in Components
 93: 
 94: ```css
 95: .card {
 96:   background: var(--color-bg-subtle);
 97:   border: 1px solid var(--color-border);
 98:   border-radius: 0.5rem;
 99:   box-shadow: var(--shadow-sm);
100:   padding: 1.5rem;
101: }
102: 
103: .card-title {
104:   color: var(--color-text);
105:   font-family: var(--font-sans);
106:   font-size: 1.125rem;
107:   font-weight: 600;
108: }
109: 
110: .card-description {
111:   color: var(--color-text-muted);
112:   margin-top: 0.5rem;
113: }
114: 
115: .button-primary {
116:   background: var(--color-accent);
117:   color: white;
118:   transition: background var(--duration-fast) var(--ease-default);
119: }
120: 
121: .button-primary:hover {
122:   background: var(--color-accent-hover);
123: }
124: ```
125: 
126: ## React Theme Provider
127: 
128: ### Complete Implementation
129: 
130: ```tsx
131: // theme-provider.tsx
132: import * as React from "react";
133: 
134: type Theme = "light" | "dark" | "system";
135: type ResolvedTheme = "light" | "dark";
136: 
137: interface ThemeProviderProps {
138:   children: React.ReactNode;
139:   defaultTheme?: Theme;
140:   storageKey?: string;
141:   attribute?: "class" | "data-theme";
142:   enableSystem?: boolean;
143:   disableTransitionOnChange?: boolean;
144: }
145: 
146: interface ThemeProviderState {
147:   theme: Theme;
148:   resolvedTheme: ResolvedTheme;
149:   setTheme: (theme: Theme) => void;
150:   toggleTheme: () => void;
151: }
152: 
153: const ThemeProviderContext = React.createContext<
154:   ThemeProviderState | undefined
155: >(undefined);
156: 
157: export function ThemeProvider({
158:   children,
159:   defaultTheme = "system",
160:   storageKey = "theme",
161:   attribute = "data-theme",
162:   enableSystem = true,
163:   disableTransitionOnChange = false,
164: }: ThemeProviderProps) {
165:   const [theme, setThemeState] = React.useState<Theme>(() => {
166:     if (typeof window === "undefined") return defaultTheme;
167:     return (localStorage.getItem(storageKey) as Theme) || defaultTheme;
168:   });
169: 
170:   const [resolvedTheme, setResolvedTheme] =
171:     React.useState<ResolvedTheme>("light");
172: 
173:   // Get system preference
174:   const getSystemTheme = React.useCallback((): ResolvedTheme => {
175:     if (typeof window === "undefined") return "light";
176:     return window.matchMedia("(prefers-color-scheme: dark)").matches
177:       ? "dark"
178:       : "light";
179:   }, []);
180: 
181:   // Apply theme to DOM
182:   const applyTheme = React.useCallback(
183:     (newTheme: ResolvedTheme) => {
184:       const root = document.documentElement;
185: 
186:       // Disable transitions temporarily
187:       if (disableTransitionOnChange) {
188:         const css = document.createElement("style");
189:         css.appendChild(
190:           document.createTextNode(
191:             `*,*::before,*::after{transition:none!important}`,
192:           ),
193:         );
194:         document.head.appendChild(css);
195: 
196:         // Force repaint
197:         (() => window.getComputedStyle(document.body))();
198: 
199:         // Remove after a tick
200:         setTimeout(() => {
201:           document.head.removeChild(css);
202:         }, 1);
203:       }
204: 
205:       // Apply attribute
206:       if (attribute === "class") {
207:         root.classList.remove("light", "dark");
208:         root.classList.add(newTheme);
209:       } else {
210:         root.setAttribute(attribute, newTheme);
211:       }
212: 
213:       // Update color-scheme for native elements
214:       root.style.colorScheme = newTheme;
215: 
216:       setResolvedTheme(newTheme);
217:     },
218:     [attribute, disableTransitionOnChange],
219:   );
220: 
221:   // Handle theme changes
222:   React.useEffect(() => {
223:     const resolved = theme === "system" ? getSystemTheme() : theme;
224:     applyTheme(resolved);
225:   }, [theme, applyTheme, getSystemTheme]);
226: 
227:   // Listen for system theme changes
228:   React.useEffect(() => {
229:     if (!enableSystem || theme !== "system") return;
230: 
231:     const mediaQuery = window.matchMedia("(prefers-color-scheme: dark)");
232: 
233:     const handleChange = () => {
234:       applyTheme(getSystemTheme());
235:     };
236: 
237:     mediaQuery.addEventListener("change", handleChange);
238:     return () => mediaQuery.removeEventListener("change", handleChange);
239:   }, [theme, enableSystem, applyTheme, getSystemTheme]);
240: 
241:   // Persist to localStorage
242:   const setTheme = React.useCallback(
243:     (newTheme: Theme) => {
244:       localStorage.setItem(storageKey, newTheme);
245:       setThemeState(newTheme);
246:     },
247:     [storageKey],
248:   );
249: 
250:   const toggleTheme = React.useCallback(() => {
251:     setTheme(resolvedTheme === "light" ? "dark" : "light");
252:   }, [resolvedTheme, setTheme]);
253: 
254:   const value = React.useMemo(
255:     () => ({
256:       theme,
257:       resolvedTheme,
258:       setTheme,
259:       toggleTheme,
260:     }),
261:     [theme, resolvedTheme, setTheme, toggleTheme],
262:   );
263: 
264:   return (
265:     <ThemeProviderContext.Provider value={value}>
266:       {children}
267:     </ThemeProviderContext.Provider>
268:   );
269: }
270: 
271: export function useTheme() {
272:   const context = React.useContext(ThemeProviderContext);
273:   if (context === undefined) {
274:     throw new Error("useTheme must be used within a ThemeProvider");
275:   }
276:   return context;
277: }
278: ```
279: 
280: ### Theme Toggle Component
281: 
282: ```tsx
283: // theme-toggle.tsx
284: import { Moon, Sun, Monitor } from "lucide-react";
285: import { useTheme } from "./theme-provider";
286: 
287: export function ThemeToggle() {
288:   const { theme, setTheme } = useTheme();
289: 
290:   return (
291:     <div className="flex items-center gap-1 rounded-lg bg-muted p-1">
292:       <button
293:         onClick={() => setTheme("light")}
294:         className={`rounded-md p-2 ${
295:           theme === "light" ? "bg-background shadow-sm" : ""
296:         }`}
297:         aria-label="Light theme"
298:       >
299:         <Sun className="h-4 w-4" />
300:       </button>
301:       <button
302:         onClick={() => setTheme("dark")}
303:         className={`rounded-md p-2 ${
304:           theme === "dark" ? "bg-background shadow-sm" : ""
305:         }`}
306:         aria-label="Dark theme"
307:       >
308:         <Moon className="h-4 w-4" />
309:       </button>
310:       <button
311:         onClick={() => setTheme("system")}
312:         className={`rounded-md p-2 ${
313:           theme === "system" ? "bg-background shadow-sm" : ""
314:         }`}
315:         aria-label="System theme"
316:       >
317:         <Monitor className="h-4 w-4" />
318:       </button>
319:     </div>
320:   );
321: }
322: ```
323: 
324: ## Multi-Brand Theming
325: 
326: ### Brand Token Structure
327: 
328: ```css
329: /* Brand A - Corporate Blue */
330: [data-brand="corporate"] {
331:   --brand-primary: #0066cc;
332:   --brand-primary-hover: #0052a3;
333:   --brand-secondary: #f0f7ff;
334:   --brand-accent: #00a3e0;
335: 
336:   --brand-font-heading: "Helvetica Neue", sans-serif;
337:   --brand-font-body: "Open Sans", sans-serif;
338: 
339:   --brand-radius: 0.25rem;
340:   --brand-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
341: }
342: 
343: /* Brand B - Modern Startup */
344: [data-brand="startup"] {
345:   --brand-primary: #7c3aed;
346:   --brand-primary-hover: #6d28d9;
347:   --brand-secondary: #faf5ff;
348:   --brand-accent: #f472b6;
349: 
350:   --brand-font-heading: "Poppins", sans-serif;
351:   --brand-font-body: "Inter", sans-serif;
352: 
353:   --brand-radius: 1rem;
354:   --brand-shadow: 0 4px 12px rgba(124, 58, 237, 0.15);
355: }
356: 
357: /* Brand C - Minimal */
358: [data-brand="minimal"] {
359:   --brand-primary: #171717;
360:   --brand-primary-hover: #404040;
361:   --brand-secondary: #fafafa;
362:   --brand-accent: #171717;
363: 
364:   --brand-font-heading: "Space Grotesk", sans-serif;
365:   --brand-font-body: "IBM Plex Sans", sans-serif;
366: 
367:   --brand-radius: 0;
368:   --brand-shadow: none;
369: }
370: ```
371: 
372: ## Accessibility Considerations
373: 
374: ### Reduced Motion
375: 
376: ```css
377: @media (prefers-reduced-motion: reduce) {
378:   :root {
379:     --duration-fast: 0ms;
380:     --duration-normal: 0ms;
381:     --duration-slow: 0ms;
382:   }
383: 
384:   *,
385:   *::before,
386:   *::after {
387:     animation-duration: 0.01ms !important;
388:     animation-iteration-count: 1 !important;
389:     transition-duration: 0.01ms !important;
390:   }
391: }
392: ```
393: 
394: ### High Contrast Mode
395: 
396: ```css
397: @media (prefers-contrast: high) {
398:   :root {
399:     --color-text: #000000;
400:     --color-text-muted: #000000;
401:     --color-bg: #ffffff;
402:     --color-border: #000000;
403:     --color-accent: #0000ee;
404:   }
405: 
406:   [data-theme="dark"] {
407:     --color-text: #ffffff;
408:     --color-text-muted: #ffffff;
409:     --color-bg: #000000;
410:     --color-border: #ffffff;
411:     --color-accent: #ffff00;
412:   }
413: }
414: ```
415: 
416: ### Forced Colors
417: 
418: ```css
419: @media (forced-colors: active) {
420:   .button {
421:     border: 2px solid currentColor;
422:   }
423: 
424:   .card {
425:     border: 1px solid CanvasText;
426:   }
427: 
428:   .link {
429:     text-decoration: underline;
430:   }
431: }
432: ```
433: 
434: ## Server-Side Rendering
435: 
436: ### Preventing Flash of Unstyled Content
437: 
438: ```tsx
439: // Inline script to prevent FOUC
440: const themeScript = `
441:   (function() {
442:     const theme = localStorage.getItem('theme') || 'system';
443:     const isDark = theme === 'dark' ||
444:       (theme === 'system' && window.matchMedia('(prefers-color-scheme: dark)').matches);
445: 
446:     document.documentElement.setAttribute('data-theme', isDark ? 'dark' : 'light');
447:     document.documentElement.style.colorScheme = isDark ? 'dark' : 'light';
448:   })();
449: `;
450: 
451: // In Next.js layout - note: inline scripts should be properly sanitized in production
452: export default function RootLayout({ children }) {
453:   return (
454:     <html lang="en" suppressHydrationWarning>
455:       <head>
456:         <script
457:           // Only use for trusted, static content
458:           // For dynamic content, use a sanitization library
459:           dangerouslySetInnerHTML={{ __html: themeScript }}
460:         />
461:       </head>
462:       <body>
463:         <ThemeProvider>{children}</ThemeProvider>
464:       </body>
465:     </html>
466:   );
467: }
468: ```
469: 
470: ## Testing Themes
471: 
472: ```tsx
473: // theme.test.tsx
474: import { render, screen } from "@testing-library/react";
475: import userEvent from "@testing-library/user-event";
476: import { ThemeProvider, useTheme } from "./theme-provider";
477: 
478: function TestComponent() {
479:   const { theme, setTheme, resolvedTheme } = useTheme();
480:   return (
481:     <div>
482:       <span data-testid="theme">{theme}</span>
483:       <span data-testid="resolved">{resolvedTheme}</span>
484:       <button onClick={() => setTheme("dark")}>Set Dark</button>
485:     </div>
486:   );
487: }
488: 
489: describe("ThemeProvider", () => {
490:   it("should default to system theme", () => {
491:     render(
492:       <ThemeProvider>
493:         <TestComponent />
494:       </ThemeProvider>,
495:     );
496: 
497:     expect(screen.getByTestId("theme")).toHaveTextContent("system");
498:   });
499: 
500:   it("should switch to dark theme", async () => {
501:     const user = userEvent.setup();
502: 
503:     render(
504:       <ThemeProvider>
505:         <TestComponent />
506:       </ThemeProvider>,
507:     );
508: 
509:     await user.click(screen.getByText("Set Dark"));
510:     expect(screen.getByTestId("theme")).toHaveTextContent("dark");
511:     expect(document.documentElement).toHaveAttribute("data-theme", "dark");
512:   });
513: });
514: ```
515: 
516: ## Resources
517: 
518: - [Web.dev: prefers-color-scheme](https://web.dev/prefers-color-scheme/)
519: - [CSS Color Scheme](https://developer.mozilla.org/en-US/docs/Web/CSS/color-scheme)
520: - [next-themes](https://github.com/pacocoursey/next-themes)
521: - [Radix UI Colors](https://www.radix-ui.com/colors)
````

## File: design-styles/README.md
````markdown
 1: # Design Styles Master Skill
 2: 
 3: Install the `design-styles/` folder as one skill using its outer `SKILL.md`. The ZIP contains a single skill entry point; `guides/*/GUIDE.md` are internal references.
 4: 
 5: ## Contents
 6: 
 7: - 12 specialist guides in five aesthetic families.
 8: - One shared theming architecture reference (sixth routing pathway).
 9: - Two original user-supplied Retro Design texture assets.
10: 
11: ## Consolidation and provenance
12: 
13: The longer `minimalist-ui` guide retains the shorter `minimalist-skill` technical protocol (differences are whitespace and added metadata, usage and limitations). Original author and source attribution remain in its frontmatter. `brutalist-skill` is now `industrial-brutalist-ui`; theming architecture is relocated from Glassmorphism to shared references. The eight inherited `design-it` parent references now name the master. Internal guide frontmatter is retained as source metadata. Style directives are scoped by the master router; original cross-platform examples remain, except for the two Retro Design code path corrections and asset setup notes.
14: 
15: Original source license declarations and attribution, where present, are retained. No blanket collection license is asserted. Texture assets were supplied by the user; their redistribution license was not independently established.
16: 
17: The archive is intended for selective loading. Read the master router first, then the relevant guide or shared reference. Copy assets into target projects and adapt framework-specific paths as described in the Retro Design guide.
````

## File: design-styles/SKILL.md
````markdown
 1: ---
 2: name: design-styles
 3: description: Select and implement a visual aesthetic for web, mobile, product UI, editorial design, or brand illustration. Use for glassmorphism, neumorphism, skeuomorphism, retro design, retro futurism, Frutiger Aero, brutalism, neo-brutalism, brutalist typography, industrial brutalism, minimalist UI, illustration style, and cross-style theming architecture.
 4: ---
 5: 
 6: # Design Styles
 7: 
 8: Master router for aesthetic direction and implementation. Load only the guide(s) needed for the task; internal GUIDE.md documents are references, not independently invoked skills.
 9: 
10: ## Workflow
11: 
12: 1. Identify the requested deliverable, existing brand, platform, design system, and aesthetic. If the aesthetic is ambiguous and materially affects the outcome, clarify or present concise options.
13: 2. Select one primary aesthetic from the routing table. Read its full guide before applying its implementation instructions. For a comparison, load only the relevant alternatives; do not combine incompatible rules by default.
14: 3. Load the shared theming reference when implementing tokens, theme switching, light/dark modes, or multiple brands. Preserve the selected aesthetic rather than importing generic example tokens unchanged.
15: 4. Adapt examples to the actual framework, dependencies, assets, and target platform. Preserve the user’s requested deliverable format; do not turn advice into implementation unless requested.
16: 5. Verify visual consistency, readable contrast, responsive behavior, keyboard and focus behavior, accessible semantics and reduced motion as applicable. Report actual verification separately from proposed checks.
17: 
18: ## Instruction precedence
19: 
20: - User requirements and established brand direction define the visual intent.
21: - Accessibility, usability, platform requirements and existing implementation contracts constrain execution; never sacrifice them for a stylistic rule.
22: - The selected aesthetic guide supplies local visual DNA and implementation techniques. Its prohibitions and mandates do not apply globally.
23: - Shared theming architecture supports the chosen aesthetic. Optional complementary styles apply only when explicitly requested or clearly compatible.
24: 
25: ## Specialist routing
26: 
27: ### Dimensional and material design
28: 
29: - [glassmorphism](guides/glassmorphism/GUIDE.md) — Web and App implementation guide for Glassmorphism. Trigger when user wants a frosted glass effect, blurred backgrounds, transparency, or a sleek MacOS-like feel.
30: - [neumorphism](guides/neumorphism/GUIDE.md) — Web and App implementation guide for Neumorphism (Soft UI). Trigger when user wants soft shadows, extruded appearance, and light source simulation.
31: - [skeuomorphism](guides/skeuomorphism/GUIDE.md) — Web and App implementation guide for Skeuomorphism. Trigger when user wants UI to mimic real-world objects, realistic textures, or physical metaphors.
32: 
33: ### Retro and nostalgic design
34: 
35: - [retro-design](guides/retro-design/GUIDE.md) — Web and App implementation guide for Retro Design (60s-80s). Trigger when user wants vintage aesthetics, warm muted colors, and nostalgic layouts.
36: - [retro-futurism](guides/retro-futurism/GUIDE.md) — Web and App implementation guide for Retro Futurism. Trigger when user wants vintage future concepts, 1950s space age aesthetics, or atompunk vibes.
37: - [frutiger-aero](guides/frutiger-aero/GUIDE.md) — Web and App implementation guide for Frutiger Aero. Trigger when user wants glossy gradients, early 2000s nature-inspired tech, glass, and water motifs.
38: 
39: ### Brutalist design
40: 
41: - [brutalism](guides/brutalism/GUIDE.md) — Web and App implementation guide for Brutalism. Trigger when user wants a raw appearance, intentionally unfinished look, and rejection of standard design conventions.
42: - [neo-brutalism](guides/neo-brutalism/GUIDE.md) — Web and App implementation guide for Neo-Brutalism. Trigger when user wants thick borders, hard shadows, bright colors, and a playful yet structured look.
43: - [brutalist-typography](guides/brutalist-typography/GUIDE.md) — Web and App implementation guide for Brutalist Typography. Trigger when user wants huge fonts, raw presentation, and aggressive layout decisions.
44: - [industrial-brutalist-ui](guides/industrial-brutalist-ui/GUIDE.md) — Raw mechanical interfaces fusing Swiss typographic print with military terminal aesthetics. Rigid grids, extreme type scale contrast, utilitarian color, analog degradation effects. For data-heavy dashboards, portfolios, or editorial sites that need to feel like declassified blueprints.
45: 
46: ### Minimalist and editorial design
47: 
48: - [minimalist-ui](guides/minimalist-ui/GUIDE.md) — Use when creating clean editorial interfaces with warm monochrome palettes, crisp borders, restrained motion, and flat bento layouts.
49: 
50: ### Illustration and brand imagery
51: 
52: - [illustration-style](guides/illustration-style/GUIDE.md) — Define an illustration style guide with visual language, color usage, and application rules.
53: 
54: ### Shared theming architecture
55: 
56: - [Theming architecture](references/theming-architecture.md) — CSS custom properties, theme switching, multi-brand token contracts and platform integration. Use independently for theming tasks or alongside a selected aesthetic.
57: 
58: ## Routing distinctions
59: 
60: - Retro Design emphasizes warm analog nostalgia (60s–80s); Retro Futurism emphasizes imagined mid-century futures; Frutiger Aero emphasizes glossy early-2000s nature-inspired technology.
61: - Brutalism emphasizes raw structure; Neo-Brutalism adds bold colors and hard offset shadows; Brutalist Typography emphasizes aggressive type scale; Industrial Brutalist UI emphasizes rigid grids and tactical telemetry (also discoverable as brutalist-skill).
62: - Minimalist UI (also minimalist-skill) is the canonical editorial minimalism guide.
63: - For texture overlays, load Retro Design and its [noise texture](guides/retro-design/assets/noise-texture.png) and [film grain](guides/retro-design/assets/film_grain.png). These are supplied assets, not assumptions about target-project paths.
64: 
65: ## Scope
66: 
67: Use this skill for aesthetic identity and style implementation. Visual Composition is complementary for spatial arrangement, hierarchy, perceptual principles and visual validation; it is not a required dependency. Do not load unrelated styles automatically.
````
