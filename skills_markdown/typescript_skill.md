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
- Only files matching these patterns are included: typescript/**/*
- Files matching these patterns are excluded: *.test.ts, docs/**
- Files matching patterns in .gitignore are excluded
- Files matching default ignore patterns are excluded
- Code comments have been removed from supported file types
- Line numbers have been added to the beginning of each line
- Content has been formatted for parsing in markdown style
- Files are sorted by Git change count (files with more changes are at the bottom)

# Directory Structure
````
typescript/
  guides/
    typescript-advanced-types/
      resources/
        implementation-playbook.md
      GUIDE.md
    typescript-core/
      GUIDE.md
    typescript-expert/
      references/
        tsconfig-strict.json
        typescript-cheatsheet.md
        utility-types.ts
      GUIDE.md
    typescript-pro/
      GUIDE.md
    typescript-scaffold/
      GUIDE.md
  references/
    async-and-errors.md
    backend-complete-examples.md
    component-patterns.md
    data-fetching.md
    database-patterns.md
    frontend-complete-examples.md
    loading-and-error-states.md
    routing-and-controllers.md
    sentry-and-monitoring.md
    services-and-repositories.md
    typescript-adapter.md
    typescript-standards.md
    validation-patterns.md
  scripts/
    component_generator.py
    ts_diagnostic.py
    type_coverage.py
  README.md
  SKILL.md
````

# Files

## File: typescript/guides/typescript-advanced-types/resources/implementation-playbook.md
````markdown
  1: # TypeScript Advanced Types Implementation Playbook
  2: 
  3: This file contains detailed patterns, checklists, and code samples referenced by the skill.
  4: 
  5: # TypeScript Advanced Types
  6: 
  7: Comprehensive guidance for mastering TypeScript's advanced type system including generics, conditional types, mapped types, template literal types, and utility types for building robust, type-safe applications.
  8: 
  9: ## When to Use This Skill
 10: 
 11: - Building type-safe libraries or frameworks
 12: - Creating reusable generic components
 13: - Implementing complex type inference logic
 14: - Designing type-safe API clients
 15: - Building form validation systems
 16: - Creating strongly-typed configuration objects
 17: - Implementing type-safe state management
 18: - Migrating JavaScript codebases to TypeScript
 19: 
 20: ## Core Concepts
 21: 
 22: ### 1. Generics
 23: 
 24: **Purpose:** Create reusable, type-flexible components while maintaining type safety.
 25: 
 26: **Basic Generic Function:**
 27: ```typescript
 28: function identity<T>(value: T): T {
 29:   return value;
 30: }
 31: 
 32: const num = identity<number>(42);        // Type: number
 33: const str = identity<string>("hello");    // Type: string
 34: const auto = identity(true);              // Type inferred: boolean
 35: ```
 36: 
 37: **Generic Constraints:**
 38: ```typescript
 39: interface HasLength {
 40:   length: number;
 41: }
 42: 
 43: function logLength<T extends HasLength>(item: T): T {
 44:   console.log(item.length);
 45:   return item;
 46: }
 47: 
 48: logLength("hello");           // OK: string has length
 49: logLength([1, 2, 3]);         // OK: array has length
 50: logLength({ length: 10 });    // OK: object has length
 51: // logLength(42);             // Error: number has no length
 52: ```
 53: 
 54: **Multiple Type Parameters:**
 55: ```typescript
 56: function merge<T, U>(obj1: T, obj2: U): T & U {
 57:   return { ...obj1, ...obj2 };
 58: }
 59: 
 60: const merged = merge(
 61:   { name: "John" },
 62:   { age: 30 }
 63: );
 64: // Type: { name: string } & { age: number }
 65: ```
 66: 
 67: ### 2. Conditional Types
 68: 
 69: **Purpose:** Create types that depend on conditions, enabling sophisticated type logic.
 70: 
 71: **Basic Conditional Type:**
 72: ```typescript
 73: type IsString<T> = T extends string ? true : false;
 74: 
 75: type A = IsString<string>;    // true
 76: type B = IsString<number>;    // false
 77: ```
 78: 
 79: **Extracting Return Types:**
 80: ```typescript
 81: type ReturnType<T> = T extends (...args: any[]) => infer R ? R : never;
 82: 
 83: function getUser() {
 84:   return { id: 1, name: "John" };
 85: }
 86: 
 87: type User = ReturnType<typeof getUser>;
 88: // Type: { id: number; name: string; }
 89: ```
 90: 
 91: **Distributive Conditional Types:**
 92: ```typescript
 93: type ToArray<T> = T extends any ? T[] : never;
 94: 
 95: type StrOrNumArray = ToArray<string | number>;
 96: // Type: string[] | number[]
 97: ```
 98: 
 99: **Nested Conditions:**
100: ```typescript
101: type TypeName<T> =
102:   T extends string ? "string" :
103:   T extends number ? "number" :
104:   T extends boolean ? "boolean" :
105:   T extends undefined ? "undefined" :
106:   T extends Function ? "function" :
107:   "object";
108: 
109: type T1 = TypeName<string>;     // "string"
110: type T2 = TypeName<() => void>; // "function"
111: ```
112: 
113: ### 3. Mapped Types
114: 
115: **Purpose:** Transform existing types by iterating over their properties.
116: 
117: **Basic Mapped Type:**
118: ```typescript
119: type Readonly<T> = {
120:   readonly [P in keyof T]: T[P];
121: };
122: 
123: interface User {
124:   id: number;
125:   name: string;
126: }
127: 
128: type ReadonlyUser = Readonly<User>;
129: // Type: { readonly id: number; readonly name: string; }
130: ```
131: 
132: **Optional Properties:**
133: ```typescript
134: type Partial<T> = {
135:   [P in keyof T]?: T[P];
136: };
137: 
138: type PartialUser = Partial<User>;
139: // Type: { id?: number; name?: string; }
140: ```
141: 
142: **Key Remapping:**
143: ```typescript
144: type Getters<T> = {
145:   [K in keyof T as `get${Capitalize<string & K>}`]: () => T[K]
146: };
147: 
148: interface Person {
149:   name: string;
150:   age: number;
151: }
152: 
153: type PersonGetters = Getters<Person>;
154: // Type: { getName: () => string; getAge: () => number; }
155: ```
156: 
157: **Filtering Properties:**
158: ```typescript
159: type PickByType<T, U> = {
160:   [K in keyof T as T[K] extends U ? K : never]: T[K]
161: };
162: 
163: interface Mixed {
164:   id: number;
165:   name: string;
166:   age: number;
167:   active: boolean;
168: }
169: 
170: type OnlyNumbers = PickByType<Mixed, number>;
171: // Type: { id: number; age: number; }
172: ```
173: 
174: ### 4. Template Literal Types
175: 
176: **Purpose:** Create string-based types with pattern matching and transformation.
177: 
178: **Basic Template Literal:**
179: ```typescript
180: type EventName = "click" | "focus" | "blur";
181: type EventHandler = `on${Capitalize<EventName>}`;
182: // Type: "onClick" | "onFocus" | "onBlur"
183: ```
184: 
185: **String Manipulation:**
186: ```typescript
187: type UppercaseGreeting = Uppercase<"hello">;  // "HELLO"
188: type LowercaseGreeting = Lowercase<"HELLO">;  // "hello"
189: type CapitalizedName = Capitalize<"john">;    // "John"
190: type UncapitalizedName = Uncapitalize<"John">; // "john"
191: ```
192: 
193: **Path Building:**
194: ```typescript
195: type Path<T> = T extends object
196:   ? { [K in keyof T]: K extends string
197:       ? `${K}` | `${K}.${Path<T[K]>}`
198:       : never
199:     }[keyof T]
200:   : never;
201: 
202: interface Config {
203:   server: {
204:     host: string;
205:     port: number;
206:   };
207:   database: {
208:     url: string;
209:   };
210: }
211: 
212: type ConfigPath = Path<Config>;
213: // Type: "server" | "database" | "server.host" | "server.port" | "database.url"
214: ```
215: 
216: ### 5. Utility Types
217: 
218: **Built-in Utility Types:**
219: 
220: ```typescript
221: // Partial<T> - Make all properties optional
222: type PartialUser = Partial<User>;
223: 
224: // Required<T> - Make all properties required
225: type RequiredUser = Required<PartialUser>;
226: 
227: // Readonly<T> - Make all properties readonly
228: type ReadonlyUser = Readonly<User>;
229: 
230: // Pick<T, K> - Select specific properties
231: type UserName = Pick<User, "name" | "email">;
232: 
233: // Omit<T, K> - Remove specific properties
234: type UserWithoutPassword = Omit<User, "password">;
235: 
236: // Exclude<T, U> - Exclude types from union
237: type T1 = Exclude<"a" | "b" | "c", "a">;  // "b" | "c"
238: 
239: // Extract<T, U> - Extract types from union
240: type T2 = Extract<"a" | "b" | "c", "a" | "b">;  // "a" | "b"
241: 
242: // NonNullable<T> - Exclude null and undefined
243: type T3 = NonNullable<string | null | undefined>;  // string
244: 
245: // Record<K, T> - Create object type with keys K and values T
246: type PageInfo = Record<"home" | "about", { title: string }>;
247: ```
248: 
249: ## Advanced Patterns
250: 
251: ### Pattern 1: Type-Safe Event Emitter
252: 
253: ```typescript
254: type EventMap = {
255:   "user:created": { id: string; name: string };
256:   "user:updated": { id: string };
257:   "user:deleted": { id: string };
258: };
259: 
260: class TypedEventEmitter<T extends Record<string, any>> {
261:   private listeners: {
262:     [K in keyof T]?: Array<(data: T[K]) => void>;
263:   } = {};
264: 
265:   on<K extends keyof T>(event: K, callback: (data: T[K]) => void): void {
266:     if (!this.listeners[event]) {
267:       this.listeners[event] = [];
268:     }
269:     this.listeners[event]!.push(callback);
270:   }
271: 
272:   emit<K extends keyof T>(event: K, data: T[K]): void {
273:     const callbacks = this.listeners[event];
274:     if (callbacks) {
275:       callbacks.forEach(callback => callback(data));
276:     }
277:   }
278: }
279: 
280: const emitter = new TypedEventEmitter<EventMap>();
281: 
282: emitter.on("user:created", (data) => {
283:   console.log(data.id, data.name);  // Type-safe!
284: });
285: 
286: emitter.emit("user:created", { id: "1", name: "John" });
287: // emitter.emit("user:created", { id: "1" });  // Error: missing 'name'
288: ```
289: 
290: ### Pattern 2: Type-Safe API Client
291: 
292: ```typescript
293: type HTTPMethod = "GET" | "POST" | "PUT" | "DELETE";
294: 
295: type EndpointConfig = {
296:   "/users": {
297:     GET: { response: User[] };
298:     POST: { body: { name: string; email: string }; response: User };
299:   };
300:   "/users/:id": {
301:     GET: { params: { id: string }; response: User };
302:     PUT: { params: { id: string }; body: Partial<User>; response: User };
303:     DELETE: { params: { id: string }; response: void };
304:   };
305: };
306: 
307: type ExtractParams<T> = T extends { params: infer P } ? P : never;
308: type ExtractBody<T> = T extends { body: infer B } ? B : never;
309: type ExtractResponse<T> = T extends { response: infer R } ? R : never;
310: 
311: class APIClient<Config extends Record<string, Record<HTTPMethod, any>>> {
312:   async request<
313:     Path extends keyof Config,
314:     Method extends keyof Config[Path]
315:   >(
316:     path: Path,
317:     method: Method,
318:     ...[options]: ExtractParams<Config[Path][Method]> extends never
319:       ? ExtractBody<Config[Path][Method]> extends never
320:         ? []
321:         : [{ body: ExtractBody<Config[Path][Method]> }]
322:       : [{
323:           params: ExtractParams<Config[Path][Method]>;
324:           body?: ExtractBody<Config[Path][Method]>;
325:         }]
326:   ): Promise<ExtractResponse<Config[Path][Method]>> {
327:     // Implementation here
328:     return {} as any;
329:   }
330: }
331: 
332: const api = new APIClient<EndpointConfig>();
333: 
334: // Type-safe API calls
335: const users = await api.request("/users", "GET");
336: // Type: User[]
337: 
338: const newUser = await api.request("/users", "POST", {
339:   body: { name: "John", email: "john@example.com" }
340: });
341: // Type: User
342: 
343: const user = await api.request("/users/:id", "GET", {
344:   params: { id: "123" }
345: });
346: // Type: User
347: ```
348: 
349: ### Pattern 3: Builder Pattern with Type Safety
350: 
351: ```typescript
352: type BuilderState<T> = {
353:   [K in keyof T]: T[K] | undefined;
354: };
355: 
356: type RequiredKeys<T> = {
357:   [K in keyof T]-?: {} extends Pick<T, K> ? never : K;
358: }[keyof T];
359: 
360: type OptionalKeys<T> = {
361:   [K in keyof T]-?: {} extends Pick<T, K> ? K : never;
362: }[keyof T];
363: 
364: type IsComplete<T, S> =
365:   RequiredKeys<T> extends keyof S
366:     ? S[RequiredKeys<T>] extends undefined
367:       ? false
368:       : true
369:     : false;
370: 
371: class Builder<T, S extends BuilderState<T> = {}> {
372:   private state: S = {} as S;
373: 
374:   set<K extends keyof T>(
375:     key: K,
376:     value: T[K]
377:   ): Builder<T, S & Record<K, T[K]>> {
378:     this.state[key] = value;
379:     return this as any;
380:   }
381: 
382:   build(
383:     this: IsComplete<T, S> extends true ? this : never
384:   ): T {
385:     return this.state as T;
386:   }
387: }
388: 
389: interface User {
390:   id: string;
391:   name: string;
392:   email: string;
393:   age?: number;
394: }
395: 
396: const builder = new Builder<User>();
397: 
398: const user = builder
399:   .set("id", "1")
400:   .set("name", "John")
401:   .set("email", "john@example.com")
402:   .build();  // OK: all required fields set
403: 
404: // const incomplete = builder
405: //   .set("id", "1")
406: //   .build();  // Error: missing required fields
407: ```
408: 
409: ### Pattern 4: Deep Readonly/Partial
410: 
411: ```typescript
412: type DeepReadonly<T> = {
413:   readonly [P in keyof T]: T[P] extends object
414:     ? T[P] extends Function
415:       ? T[P]
416:       : DeepReadonly<T[P]>
417:     : T[P];
418: };
419: 
420: type DeepPartial<T> = {
421:   [P in keyof T]?: T[P] extends object
422:     ? T[P] extends Array<infer U>
423:       ? Array<DeepPartial<U>>
424:       : DeepPartial<T[P]>
425:     : T[P];
426: };
427: 
428: interface Config {
429:   server: {
430:     host: string;
431:     port: number;
432:     ssl: {
433:       enabled: boolean;
434:       cert: string;
435:     };
436:   };
437:   database: {
438:     url: string;
439:     pool: {
440:       min: number;
441:       max: number;
442:     };
443:   };
444: }
445: 
446: type ReadonlyConfig = DeepReadonly<Config>;
447: // All nested properties are readonly
448: 
449: type PartialConfig = DeepPartial<Config>;
450: // All nested properties are optional
451: ```
452: 
453: ### Pattern 5: Type-Safe Form Validation
454: 
455: ```typescript
456: type ValidationRule<T> = {
457:   validate: (value: T) => boolean;
458:   message: string;
459: };
460: 
461: type FieldValidation<T> = {
462:   [K in keyof T]?: ValidationRule<T[K]>[];
463: };
464: 
465: type ValidationErrors<T> = {
466:   [K in keyof T]?: string[];
467: };
468: 
469: class FormValidator<T extends Record<string, any>> {
470:   constructor(private rules: FieldValidation<T>) {}
471: 
472:   validate(data: T): ValidationErrors<T> | null {
473:     const errors: ValidationErrors<T> = {};
474:     let hasErrors = false;
475: 
476:     for (const key in this.rules) {
477:       const fieldRules = this.rules[key];
478:       const value = data[key];
479: 
480:       if (fieldRules) {
481:         const fieldErrors: string[] = [];
482: 
483:         for (const rule of fieldRules) {
484:           if (!rule.validate(value)) {
485:             fieldErrors.push(rule.message);
486:           }
487:         }
488: 
489:         if (fieldErrors.length > 0) {
490:           errors[key] = fieldErrors;
491:           hasErrors = true;
492:         }
493:       }
494:     }
495: 
496:     return hasErrors ? errors : null;
497:   }
498: }
499: 
500: interface LoginForm {
501:   email: string;
502:   password: string;
503: }
504: 
505: const validator = new FormValidator<LoginForm>({
506:   email: [
507:     {
508:       validate: (v) => v.includes("@"),
509:       message: "Email must contain @"
510:     },
511:     {
512:       validate: (v) => v.length > 0,
513:       message: "Email is required"
514:     }
515:   ],
516:   password: [
517:     {
518:       validate: (v) => v.length >= 8,
519:       message: "Password must be at least 8 characters"
520:     }
521:   ]
522: });
523: 
524: const errors = validator.validate({
525:   email: "invalid",
526:   password: "short"
527: });
528: // Type: { email?: string[]; password?: string[]; } | null
529: ```
530: 
531: ### Pattern 6: Discriminated Unions
532: 
533: ```typescript
534: type Success<T> = {
535:   status: "success";
536:   data: T;
537: };
538: 
539: type Error = {
540:   status: "error";
541:   error: string;
542: };
543: 
544: type Loading = {
545:   status: "loading";
546: };
547: 
548: type AsyncState<T> = Success<T> | Error | Loading;
549: 
550: function handleState<T>(state: AsyncState<T>): void {
551:   switch (state.status) {
552:     case "success":
553:       console.log(state.data);  // Type: T
554:       break;
555:     case "error":
556:       console.log(state.error);  // Type: string
557:       break;
558:     case "loading":
559:       console.log("Loading...");
560:       break;
561:   }
562: }
563: 
564: // Type-safe state machine
565: type State =
566:   | { type: "idle" }
567:   | { type: "fetching"; requestId: string }
568:   | { type: "success"; data: any }
569:   | { type: "error"; error: Error };
570: 
571: type Event =
572:   | { type: "FETCH"; requestId: string }
573:   | { type: "SUCCESS"; data: any }
574:   | { type: "ERROR"; error: Error }
575:   | { type: "RESET" };
576: 
577: function reducer(state: State, event: Event): State {
578:   switch (state.type) {
579:     case "idle":
580:       return event.type === "FETCH"
581:         ? { type: "fetching", requestId: event.requestId }
582:         : state;
583:     case "fetching":
584:       if (event.type === "SUCCESS") {
585:         return { type: "success", data: event.data };
586:       }
587:       if (event.type === "ERROR") {
588:         return { type: "error", error: event.error };
589:       }
590:       return state;
591:     case "success":
592:     case "error":
593:       return event.type === "RESET" ? { type: "idle" } : state;
594:   }
595: }
596: ```
597: 
598: ## Type Inference Techniques
599: 
600: ### 1. Infer Keyword
601: 
602: ```typescript
603: // Extract array element type
604: type ElementType<T> = T extends (infer U)[] ? U : never;
605: 
606: type NumArray = number[];
607: type Num = ElementType<NumArray>;  // number
608: 
609: // Extract promise type
610: type PromiseType<T> = T extends Promise<infer U> ? U : never;
611: 
612: type AsyncNum = PromiseType<Promise<number>>;  // number
613: 
614: // Extract function parameters
615: type Parameters<T> = T extends (...args: infer P) => any ? P : never;
616: 
617: function foo(a: string, b: number) {}
618: type FooParams = Parameters<typeof foo>;  // [string, number]
619: ```
620: 
621: ### 2. Type Guards
622: 
623: ```typescript
624: function isString(value: unknown): value is string {
625:   return typeof value === "string";
626: }
627: 
628: function isArrayOf<T>(
629:   value: unknown,
630:   guard: (item: unknown) => item is T
631: ): value is T[] {
632:   return Array.isArray(value) && value.every(guard);
633: }
634: 
635: const data: unknown = ["a", "b", "c"];
636: 
637: if (isArrayOf(data, isString)) {
638:   data.forEach(s => s.toUpperCase());  // Type: string[]
639: }
640: ```
641: 
642: ### 3. Assertion Functions
643: 
644: ```typescript
645: function assertIsString(value: unknown): asserts value is string {
646:   if (typeof value !== "string") {
647:     throw new Error("Not a string");
648:   }
649: }
650: 
651: function processValue(value: unknown) {
652:   assertIsString(value);
653:   // value is now typed as string
654:   console.log(value.toUpperCase());
655: }
656: ```
657: 
658: ## Best Practices
659: 
660: 1. **Use `unknown` over `any`**: Enforce type checking
661: 2. **Prefer `interface` for object shapes**: Better error messages
662: 3. **Use `type` for unions and complex types**: More flexible
663: 4. **Leverage type inference**: Let TypeScript infer when possible
664: 5. **Create helper types**: Build reusable type utilities
665: 6. **Use const assertions**: Preserve literal types
666: 7. **Avoid type assertions**: Use type guards instead
667: 8. **Document complex types**: Add JSDoc comments
668: 9. **Use strict mode**: Enable all strict compiler options
669: 10. **Test your types**: Use type tests to verify type behavior
670: 
671: ## Type Testing
672: 
673: ```typescript
674: // Type assertion tests
675: type AssertEqual<T, U> =
676:   [T] extends [U]
677:     ? [U] extends [T]
678:       ? true
679:       : false
680:     : false;
681: 
682: type Test1 = AssertEqual<string, string>;        // true
683: type Test2 = AssertEqual<string, number>;        // false
684: type Test3 = AssertEqual<string | number, string>; // false
685: 
686: // Expect error helper
687: type ExpectError<T extends never> = T;
688: 
689: // Example usage
690: type ShouldError = ExpectError<AssertEqual<string, number>>;
691: ```
692: 
693: ## Common Pitfalls
694: 
695: 1. **Over-using `any`**: Defeats the purpose of TypeScript
696: 2. **Ignoring strict null checks**: Can lead to runtime errors
697: 3. **Too complex types**: Can slow down compilation
698: 4. **Not using discriminated unions**: Misses type narrowing opportunities
699: 5. **Forgetting readonly modifiers**: Allows unintended mutations
700: 6. **Circular type references**: Can cause compiler errors
701: 7. **Not handling edge cases**: Like empty arrays or null values
702: 
703: ## Performance Considerations
704: 
705: - Avoid deeply nested conditional types
706: - Use simple types when possible
707: - Cache complex type computations
708: - Limit recursion depth in recursive types
709: - Use build tools to skip type checking in production
710: 
711: ## Resources
712: 
713: - **TypeScript Handbook**: https://www.typescriptlang.org/docs/handbook/
714: - **Type Challenges**: https://github.com/type-challenges/type-challenges
715: - **TypeScript Deep Dive**: https://basarat.gitbook.io/typescript/
716: - **Effective TypeScript**: Book by Dan Vanderkam
````

## File: typescript/guides/typescript-advanced-types/GUIDE.md
````markdown
 1: ---
 2: name: typescript-advanced-types
 3: description: "Comprehensive guidance for mastering TypeScript's advanced type system including generics, conditional types, mapped types, template literal types, and utility types for building robust, type-safe applications."
 4: risk: safe
 5: source: community
 6: date_added: "2026-02-27"
 7: ---
 8: 
 9: # TypeScript Advanced Types
10: 
11: Comprehensive guidance for mastering TypeScript's advanced type system including generics, conditional types, mapped types, template literal types, and utility types for building robust, type-safe applications.
12: 
13: ## Use this skill when
14: 
15: - Building type-safe libraries or frameworks
16: - Creating reusable generic components
17: - Implementing complex type inference logic
18: - Designing type-safe API clients
19: - Building form validation systems
20: - Creating strongly-typed configuration objects
21: - Implementing type-safe state management
22: - Migrating JavaScript codebases to TypeScript
23: 
24: ## Do not use this skill when
25: 
26: - The task is unrelated to typescript advanced types
27: - You need a different domain or tool outside this scope
28: 
29: ## Instructions
30: 
31: - Clarify goals, constraints, and required inputs.
32: - Apply relevant best practices and validate outcomes.
33: - Provide actionable steps and verification.
34: - If detailed examples are required, open `resources/implementation-playbook.md`.
35: 
36: ## Resources
37: 
38: - `resources/implementation-playbook.md` for detailed patterns and examples.
39: 
40: ## Limitations
41: - Use this skill only when the task clearly matches the scope described above.
42: - Do not treat the output as a substitute for environment-specific validation, testing, or expert review.
43: - Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.
````

## File: typescript/guides/typescript-core/GUIDE.md
````markdown
  1: ---
  2: name: "typescript"
  3: description: "Language-specific super-code guidelines for typescript. Use when working with typescript."
  4: source: "community_canonical"
  5: risk: "unknown"
  6: license: "not_declared_upstream"
  7: ---
  8: # TypeScript / JavaScript: Idiomatic Efficiency Reference
  9: 
 10: ## When to Use
 11: - Use this skill when the task matches this description: Language-specific super-code guidelines for typescript.
 12: 
 13: ## Table of Contents
 14: 1. [Array & Object Operations](#arrays)
 15: 2. [Destructuring & Spread](#destructuring)
 16: 3. [Async / Promises](#async)
 17: 4. [Functions & Closures](#functions)
 18: 5. [TypeScript Types](#types)
 19: 6. [React (if applicable)](#react)
 20: 7. [Anti-patterns specific to TS/JS](#antipatterns)
 21: 
 22: ---
 23: 
 24: ## 1. Array & Object Operations {#arrays}
 25: 
 26: ```ts
 27: // ❌ Imperative push loop
 28: const result: string[] = []
 29: for (const item of items) {
 30:     if (item.active) result.push(item.name.toUpperCase())
 31: }
 32: 
 33: // ✅
 34: const result = items.filter(i => i.active).map(i => i.name.toUpperCase())
 35: ```
 36: 
 37: ```ts
 38: // ❌ Manual reduce for sum
 39: let total = 0
 40: for (const o of orders) total += o.amount
 41: 
 42: // ✅
 43: const total = orders.reduce((sum, o) => sum + o.amount, 0)
 44: ```
 45: 
 46: ```ts
 47: // ❌ Manual object copy + override
 48: const updated = Object.assign({}, user)
 49: updated.name = "Alice"
 50: 
 51: // ✅
 52: const updated = { ...user, name: "Alice" }
 53: ```
 54: 
 55: ```ts
 56: // ❌ Existence check before property access
 57: const city = user.address ? user.address.city : undefined
 58: 
 59: // ✅
 60: const city = user.address?.city
 61: ```
 62: 
 63: ---
 64: 
 65: ## 2. Destructuring & Spread {#destructuring}
 66: 
 67: ```ts
 68: // ❌ Separate variable assignments
 69: const name = user.name
 70: const age = user.age
 71: 
 72: // ✅
 73: const { name, age } = user
 74: ```
 75: 
 76: ```ts
 77: // ❌ Index access for array elements
 78: const first = arr[0]
 79: const second = arr[1]
 80: 
 81: // ✅
 82: const [first, second] = arr
 83: ```
 84: 
 85: ```ts
 86: // ❌ Merging arrays with concat
 87: const merged = a.concat(b).concat(c)
 88: 
 89: // ✅
 90: const merged = [...a, ...b, ...c]
 91: ```
 92: 
 93: ```ts
 94: // ❌ Omitting a key by delete (mutates)
 95: const copy = { ...obj }
 96: delete copy.password
 97: 
 98: // ✅ — destructure to omit
 99: const { password, ...safe } = obj
100: ```
101: 
102: ---
103: 
104: ## 3. Async / Promises {#async}
105: 
106: ```ts
107: // ❌ Promise chain when async/await is cleaner
108: fetchUser(id)
109:     .then(user => fetchOrders(user.id))
110:     .then(orders => process(orders))
111:     .catch(handleError)
112: 
113: // ✅
114: try {
115:     const user = await fetchUser(id)
116:     const orders = await fetchOrders(user.id)
117:     process(orders)
118: } catch (e) {
119:     handleError(e)
120: }
121: ```
122: 
123: ```ts
124: // ❌ Sequential awaits for independent operations
125: const user = await fetchUser(id)
126: const config = await fetchConfig()
127: 
128: // ✅ — run in parallel
129: const [user, config] = await Promise.all([fetchUser(id), fetchConfig()])
130: ```
131: 
132: ```ts
133: // ❌ Wrapping already-async function in new Promise
134: const result = await new Promise((resolve) => {
135:     someAsyncFn().then(resolve)
136: })
137: 
138: // ✅
139: const result = await someAsyncFn()
140: ```
141: 
142: **Don't `await` inside a `.map()` without `Promise.all` — it sequences what should be parallel.**
143: 
144: ---
145: 
146: ## 4. Functions & Closures {#functions}
147: 
148: ```ts
149: // ❌ Arrow function with unnecessary block body
150: const double = (x: number) => { return x * 2 }
151: 
152: // ✅
153: const double = (x: number) => x * 2
154: ```
155: 
156: ```ts
157: // ❌ Default parameter with if-guard
158: function greet(name?: string) {
159:     if (!name) name = "World"
160:     return `Hello, ${name}`
161: }
162: 
163: // ✅
164: function greet(name = "World") {
165:     return `Hello, ${name}`
166: }
167: ```
168: 
169: ```ts
170: // ❌ IIFE for no reason in module scope
171: ;(function() {
172:     const x = compute()
173:     doSomething(x)
174: })()
175: 
176: // ✅ — just top-level statements in a module
177: const x = compute()
178: doSomething(x)
179: ```
180: 
181: ---
182: 
183: ## 5. TypeScript Types {#types}
184: 
185: ```ts
186: // ❌ Explicit return type when inference is obvious
187: function add(a: number, b: number): number {
188:     return a + b
189: }
190: 
191: // ✅ — let TS infer simple return types
192: function add(a: number, b: number) {
193:     return a + b
194: }
195: ```
196: 
197: ```ts
198: // ❌ any
199: function process(data: any) { ... }
200: 
201: // ✅ — use unknown + type guard, or a proper type/generic
202: function process<T extends Record<string, unknown>>(data: T) { ... }
203: ```
204: 
205: ```ts
206: // ❌ Redundant interface for single-use inline shape
207: interface UserNameProps { name: string }
208: function UserName({ name }: UserNameProps) { ... }
209: 
210: // ✅ — inline for single-use
211: function UserName({ name }: { name: string }) { ... }
212: // Extract interface when reused in 2+ places
213: ```
214: 
215: ```ts
216: // ❌ Type assertion (as) to silence a real type error
217: const el = document.getElementById("app") as HTMLDivElement
218: el.innerText = "hi" // crashes if el is null
219: 
220: // ✅
221: const el = document.getElementById("app")
222: if (!(el instanceof HTMLDivElement)) throw new Error("Missing #app")
223: el.innerText = "hi"
224: ```
225: 
226: **Prefer `type` for unions/intersections/aliases; `interface` for extensible object shapes.**
227: 
228: ---
229: 
230: ## 6. React (if applicable) {#react}
231: 
232: ```tsx
233: // ❌ Effect for derived state
234: const [doubled, setDoubled] = useState(0)
235: useEffect(() => { setDoubled(count * 2) }, [count])
236: 
237: // ✅ — compute during render
238: const doubled = count * 2
239: ```
240: 
241: ```tsx
242: // ❌ useCallback everywhere by default
243: const handler = useCallback(() => doSomething(id), [id])
244: 
245: // ✅ — only when passed to memoized child or used as effect dep
246: // Otherwise: const handler = () => doSomething(id)
247: ```
248: 
249: ```tsx
250: // ❌ Passing object literal as prop (new reference each render)
251: <Component config={{ debug: true }} />
252: 
253: // ✅
254: const config = useMemo(() => ({ debug: true }), [])
255: <Component config={config} />
256: // Or if truly static: define outside component
257: const CONFIG = { debug: true }
258: ```
259: 
260: ```tsx
261: // ❌ Index as key in list that can reorder/filter
262: items.map((item, i) => <Row key={i} {...item} />)
263: 
264: // ✅
265: items.map(item => <Row key={item.id} {...item} />)
266: ```
267: 
268: ---
269: 
270: ## 7. Anti-patterns specific to TS/JS {#antipatterns}
271: 
272: | Anti-pattern | Preferred |
273: |---|---|
274: | `== null` (loose) | `=== null` or `?? / ?.` |
275: | `typeof x === "undefined"` | `x === undefined` or `x == null` (when both null/undefined ok) |
276: | `!!x` when boolean coercion is implied | `Boolean(x)` for clarity, or just `x` in conditionals |
277: | `var` | `const` by default, `let` when reassigned |
278: | `for...in` on arrays | `for...of` or array methods |
279: | String template literal with no interpolation | plain string `'...'` |
280: | `console.log` left in production code | remove or use a logger |
281: | `Object.keys(obj).forEach(...)` | `for (const [k, v] of Object.entries(obj))` |
282: | Nested ternaries beyond 2 levels | if/else or early return |
283: | `try { ... } catch (e) {}` (silent swallow) | log or rethrow |
284: 
285: 
286: 
287: ## Limitations
288: - These are language-specific guidelines and do not cover overall architectural decisions.
289: - Over-compression might reduce readability; apply judgement.
290: 
291: ## Source variants
292: 
293: The three supplied core guides have identical bodies. The retained frontmatter is from the canonical community version; the two alternate copies declare source: community, risk: safe, date_added: 2026-06-16. No upstream license was declared in the canonical copy.
````

## File: typescript/guides/typescript-expert/references/tsconfig-strict.json
````json
 1: {
 2:     "$schema": "https://json.schemastore.org/tsconfig",
 3:     "display": "Strict TypeScript 5.x",
 4:     "compilerOptions": {
 5:         // =========================================================================
 6:         // STRICTNESS (Maximum Type Safety)
 7:         // =========================================================================
 8:         "strict": true,
 9:         "noUncheckedIndexedAccess": true,
10:         "noImplicitOverride": true,
11:         "noPropertyAccessFromIndexSignature": true,
12:         "exactOptionalPropertyTypes": true,
13:         "noFallthroughCasesInSwitch": true,
14:         "forceConsistentCasingInFileNames": true,
15:         // =========================================================================
16:         // MODULE SYSTEM (Modern ESM)
17:         // =========================================================================
18:         "module": "ESNext",
19:         "moduleResolution": "bundler",
20:         "resolveJsonModule": true,
21:         "esModuleInterop": true,
22:         "allowSyntheticDefaultImports": true,
23:         "isolatedModules": true,
24:         "verbatimModuleSyntax": true,
25:         // =========================================================================
26:         // OUTPUT
27:         // =========================================================================
28:         "target": "ES2022",
29:         "lib": [
30:             "ES2022",
31:             "DOM",
32:             "DOM.Iterable"
33:         ],
34:         "declaration": true,
35:         "declarationMap": true,
36:         "sourceMap": true,
37:         // =========================================================================
38:         // PERFORMANCE
39:         // =========================================================================
40:         "skipLibCheck": true,
41:         "incremental": true,
42:         // =========================================================================
43:         // PATH ALIASES
44:         // =========================================================================
45:         "baseUrl": ".",
46:         "paths": {
47:             "@/*": [
48:                 "./src/*"
49:             ],
50:             "@/components/*": [
51:                 "./src/components/*"
52:             ],
53:             "@/lib/*": [
54:                 "./src/lib/*"
55:             ],
56:             "@/types/*": [
57:                 "./src/types/*"
58:             ],
59:             "@/utils/*": [
60:                 "./src/utils/*"
61:             ]
62:         },
63:         // =========================================================================
64:         // JSX (for React projects)
65:         // =========================================================================
66:         // "jsx": "react-jsx",
67:         // =========================================================================
68:         // EMIT
69:         // =========================================================================
70:         "noEmit": true, // Let bundler handle emit
71:         // "outDir": "./dist",
72:         // "rootDir": "./src",
73:         // =========================================================================
74:         // DECORATORS (if needed)
75:         // =========================================================================
76:         // "experimentalDecorators": true,
77:         // "emitDecoratorMetadata": true
78:     },
79:     "include": [
80:         "src/**/*.ts",
81:         "src/**/*.tsx",
82:         "src/**/*.d.ts"
83:     ],
84:     "exclude": [
85:         "node_modules",
86:         "dist",
87:         "build",
88:         "coverage",
89:         "**/*.test.ts",
90:         "**/*.spec.ts"
91:     ]
92: }
````

## File: typescript/guides/typescript-expert/references/typescript-cheatsheet.md
````markdown
  1: # TypeScript Cheatsheet
  2: 
  3: ## Type Basics
  4: 
  5: ```typescript
  6: // Primitives
  7: const name: string = 'John'
  8: const age: number = 30
  9: const isActive: boolean = true
 10: const nothing: null = null
 11: const notDefined: undefined = undefined
 12: 
 13: // Arrays
 14: const numbers: number[] = [1, 2, 3]
 15: const strings: Array<string> = ['a', 'b', 'c']
 16: 
 17: // Tuple
 18: const tuple: [string, number] = ['hello', 42]
 19: 
 20: // Object
 21: const user: { name: string; age: number } = { name: 'John', age: 30 }
 22: 
 23: // Union
 24: const value: string | number = 'hello'
 25: 
 26: // Literal
 27: const direction: 'up' | 'down' | 'left' | 'right' = 'up'
 28: 
 29: // Any vs Unknown
 30: const anyValue: any = 'anything'     // ❌ Avoid
 31: const unknownValue: unknown = 'safe' // ✅ Prefer, requires narrowing
 32: ```
 33: 
 34: ## Type Aliases & Interfaces
 35: 
 36: ```typescript
 37: // Type Alias
 38: type Point = {
 39:   x: number
 40:   y: number
 41: }
 42: 
 43: // Interface (preferred for objects)
 44: interface User {
 45:   id: string
 46:   name: string
 47:   email?: string  // Optional
 48:   readonly createdAt: Date  // Readonly
 49: }
 50: 
 51: // Extending
 52: interface Admin extends User {
 53:   permissions: string[]
 54: }
 55: 
 56: // Intersection
 57: type AdminUser = User & { permissions: string[] }
 58: ```
 59: 
 60: ## Generics
 61: 
 62: ```typescript
 63: // Generic function
 64: function identity<T>(value: T): T {
 65:   return value
 66: }
 67: 
 68: // Generic with constraint
 69: function getLength<T extends { length: number }>(item: T): number {
 70:   return item.length
 71: }
 72: 
 73: // Generic interface
 74: interface ApiResponse<T> {
 75:   data: T
 76:   status: number
 77:   message: string
 78: }
 79: 
 80: // Generic with default
 81: type Container<T = string> = {
 82:   value: T
 83: }
 84: 
 85: // Multiple generics
 86: function merge<T, U>(obj1: T, obj2: U): T & U {
 87:   return { ...obj1, ...obj2 }
 88: }
 89: ```
 90: 
 91: ## Utility Types
 92: 
 93: ```typescript
 94: interface User {
 95:   id: string
 96:   name: string
 97:   email: string
 98:   age: number
 99: }
100: 
101: // Partial - all optional
102: type PartialUser = Partial<User>
103: 
104: // Required - all required
105: type RequiredUser = Required<User>
106: 
107: // Readonly - all readonly
108: type ReadonlyUser = Readonly<User>
109: 
110: // Pick - select properties
111: type UserName = Pick<User, 'id' | 'name'>
112: 
113: // Omit - exclude properties
114: type UserWithoutEmail = Omit<User, 'email'>
115: 
116: // Record - key-value map
117: type UserMap = Record<string, User>
118: 
119: // Extract - extract from union
120: type StringOrNumber = string | number | boolean
121: type OnlyStrings = Extract<StringOrNumber, string>
122: 
123: // Exclude - exclude from union
124: type NotString = Exclude<StringOrNumber, string>
125: 
126: // NonNullable - remove null/undefined
127: type MaybeString = string | null | undefined
128: type DefinitelyString = NonNullable<MaybeString>
129: 
130: // ReturnType - get function return type
131: function getUser() { return { name: 'John' } }
132: type UserReturn = ReturnType<typeof getUser>
133: 
134: // Parameters - get function parameters
135: type GetUserParams = Parameters<typeof getUser>
136: 
137: // Awaited - unwrap Promise
138: type ResolvedUser = Awaited<Promise<User>>
139: ```
140: 
141: ## Conditional Types
142: 
143: ```typescript
144: // Basic conditional
145: type IsString<T> = T extends string ? true : false
146: 
147: // Infer keyword
148: type UnwrapPromise<T> = T extends Promise<infer U> ? U : T
149: 
150: // Distributive conditional
151: type ToArray<T> = T extends any ? T[] : never
152: type Result = ToArray<string | number>  // string[] | number[]
153: 
154: // NonDistributive
155: type ToArrayNonDist<T> = [T] extends [any] ? T[] : never
156: ```
157: 
158: ## Template Literal Types
159: 
160: ```typescript
161: type Color = 'red' | 'green' | 'blue'
162: type Size = 'small' | 'medium' | 'large'
163: 
164: // Combine
165: type ColorSize = `${Color}-${Size}`
166: // 'red-small' | 'red-medium' | 'red-large' | ...
167: 
168: // Event handlers
169: type EventName = 'click' | 'focus' | 'blur'
170: type EventHandler = `on${Capitalize<EventName>}`
171: // 'onClick' | 'onFocus' | 'onBlur'
172: ```
173: 
174: ## Mapped Types
175: 
176: ```typescript
177: // Basic mapped type
178: type Optional<T> = {
179:   [K in keyof T]?: T[K]
180: }
181: 
182: // With key remapping
183: type Getters<T> = {
184:   [K in keyof T as `get${Capitalize<string & K>}`]: () => T[K]
185: }
186: 
187: // Filter keys
188: type OnlyStrings<T> = {
189:   [K in keyof T as T[K] extends string ? K : never]: T[K]
190: }
191: ```
192: 
193: ## Type Guards
194: 
195: ```typescript
196: // typeof guard
197: function process(value: string | number) {
198:   if (typeof value === 'string') {
199:     return value.toUpperCase()  // string
200:   }
201:   return value.toFixed(2)  // number
202: }
203: 
204: // instanceof guard
205: class Dog { bark() {} }
206: class Cat { meow() {} }
207: 
208: function makeSound(animal: Dog | Cat) {
209:   if (animal instanceof Dog) {
210:     animal.bark()
211:   } else {
212:     animal.meow()
213:   }
214: }
215: 
216: // in guard
217: interface Bird { fly(): void }
218: interface Fish { swim(): void }
219: 
220: function move(animal: Bird | Fish) {
221:   if ('fly' in animal) {
222:     animal.fly()
223:   } else {
224:     animal.swim()
225:   }
226: }
227: 
228: // Custom type guard
229: function isString(value: unknown): value is string {
230:   return typeof value === 'string'
231: }
232: 
233: // Assertion function
234: function assertIsString(value: unknown): asserts value is string {
235:   if (typeof value !== 'string') {
236:     throw new Error('Not a string')
237:   }
238: }
239: ```
240: 
241: ## Discriminated Unions
242: 
243: ```typescript
244: // With type discriminant
245: type Success<T> = { type: 'success'; data: T }
246: type Error = { type: 'error'; message: string }
247: type Loading = { type: 'loading' }
248: 
249: type State<T> = Success<T> | Error | Loading
250: 
251: function handle<T>(state: State<T>) {
252:   switch (state.type) {
253:     case 'success':
254:       return state.data  // T
255:     case 'error':
256:       return state.message  // string
257:     case 'loading':
258:       return null
259:   }
260: }
261: 
262: // Exhaustive check
263: function assertNever(value: never): never {
264:   throw new Error(`Unexpected value: ${value}`)
265: }
266: ```
267: 
268: ## Branded Types
269: 
270: ```typescript
271: // Create branded type
272: type Brand<K, T> = K & { __brand: T }
273: 
274: type UserId = Brand<string, 'UserId'>
275: type OrderId = Brand<string, 'OrderId'>
276: 
277: // Constructor functions
278: function createUserId(id: string): UserId {
279:   return id as UserId
280: }
281: 
282: function createOrderId(id: string): OrderId {
283:   return id as OrderId
284: }
285: 
286: // Usage - prevents mixing
287: function getOrder(orderId: OrderId, userId: UserId) {}
288: 
289: const userId = createUserId('user-123')
290: const orderId = createOrderId('order-456')
291: 
292: getOrder(orderId, userId)  // ✅ OK
293: // getOrder(userId, orderId)  // ❌ Error - types don't match
294: ```
295: 
296: ## Module Declarations
297: 
298: ```typescript
299: // Declare module for untyped package
300: declare module 'untyped-package' {
301:   export function doSomething(): void
302:   export const value: string
303: }
304: 
305: // Augment existing module
306: declare module 'express' {
307:   interface Request {
308:     user?: { id: string }
309:   }
310: }
311: 
312: // Declare global
313: declare global {
314:   interface Window {
315:     myGlobal: string
316:   }
317: }
318: ```
319: 
320: ## TSConfig Essentials
321: 
322: ```json
323: {
324:   "compilerOptions": {
325:     // Strictness
326:     "strict": true,
327:     "noUncheckedIndexedAccess": true,
328:     "noImplicitOverride": true,
329:     
330:     // Modules
331:     "module": "ESNext",
332:     "moduleResolution": "bundler",
333:     "esModuleInterop": true,
334:     
335:     // Output
336:     "target": "ES2022",
337:     "lib": ["ES2022", "DOM"],
338:     
339:     // Performance
340:     "skipLibCheck": true,
341:     "incremental": true,
342:     
343:     // Paths
344:     "baseUrl": ".",
345:     "paths": {
346:       "@/*": ["./src/*"]
347:     }
348:   }
349: }
350: ```
351: 
352: ## Best Practices
353: 
354: ```typescript
355: // ✅ Prefer interface for objects
356: interface User {
357:   name: string
358: }
359: 
360: // ✅ Use const assertions
361: const routes = ['home', 'about'] as const
362: 
363: // ✅ Use satisfies for validation
364: const config = {
365:   api: 'https://api.example.com'
366: } satisfies Record<string, string>
367: 
368: // ✅ Use unknown over any
369: function parse(input: unknown) {
370:   if (typeof input === 'string') {
371:     return JSON.parse(input)
372:   }
373: }
374: 
375: // ✅ Explicit return types for public APIs
376: export function getUser(id: string): User | null {
377:   // ...
378: }
379: 
380: // ❌ Avoid
381: const data: any = fetchData()
382: data.anything.goes.wrong  // No type safety
383: ```
````

## File: typescript/guides/typescript-expert/references/utility-types.ts
````typescript
  1: export type Brand<K, T> = K & { readonly __brand: T }
  2: 
  3: 
  4: export type UserId = Brand<string, 'UserId'>
  5: export type Email = Brand<string, 'Email'>
  6: export type UUID = Brand<string, 'UUID'>
  7: export type Timestamp = Brand<number, 'Timestamp'>
  8: export type PositiveNumber = Brand<number, 'PositiveNumber'>
  9: 
 10: 
 11: 
 12: 
 13: 
 14: 
 15: 
 16: 
 17: export type Result<T, E = Error> =
 18:     | { success: true; data: T }
 19:     | { success: false; error: E }
 20: 
 21: export const ok = <T>(data: T): Result<T, never> => ({
 22:     success: true,
 23:     data
 24: })
 25: 
 26: export const err = <E>(error: E): Result<never, E> => ({
 27:     success: false,
 28:     error
 29: })
 30: 
 31: 
 32: 
 33: 
 34: 
 35: 
 36: 
 37: 
 38: export type Option<T> = Some<T> | None
 39: 
 40: export type Some<T> = { type: 'some'; value: T }
 41: export type None = { type: 'none' }
 42: 
 43: export const some = <T>(value: T): Some<T> => ({ type: 'some', value })
 44: export const none: None = { type: 'none' }
 45: 
 46: 
 47: 
 48: 
 49: 
 50: 
 51: 
 52: 
 53: export type DeepReadonly<T> = T extends (...args: any[]) => any
 54:     ? T
 55:     : T extends object
 56:     ? { readonly [K in keyof T]: DeepReadonly<T[K]> }
 57:     : T
 58: 
 59: 
 60: 
 61: 
 62: export type DeepPartial<T> = T extends object
 63:     ? { [K in keyof T]?: DeepPartial<T[K]> }
 64:     : T
 65: 
 66: 
 67: 
 68: 
 69: export type DeepRequired<T> = T extends object
 70:     ? { [K in keyof T]-?: DeepRequired<T[K]> }
 71:     : T
 72: 
 73: 
 74: 
 75: 
 76: export type DeepMutable<T> = T extends object
 77:     ? { -readonly [K in keyof T]: DeepMutable<T[K]> }
 78:     : T
 79: 
 80: 
 81: 
 82: 
 83: 
 84: 
 85: 
 86: 
 87: export type KeysOfType<T, V> = {
 88:     [K in keyof T]: T[K] extends V ? K : never
 89: }[keyof T]
 90: 
 91: 
 92: 
 93: 
 94: export type PickByType<T, V> = Pick<T, KeysOfType<T, V>>
 95: 
 96: 
 97: 
 98: 
 99: export type OmitByType<T, V> = Omit<T, KeysOfType<T, V>>
100: 
101: 
102: 
103: 
104: export type PartialBy<T, K extends keyof T> = Omit<T, K> & Partial<Pick<T, K>>
105: 
106: 
107: 
108: 
109: export type RequiredBy<T, K extends keyof T> = Omit<T, K> & Required<Pick<T, K>>
110: 
111: 
112: 
113: 
114: export type ReadonlyBy<T, K extends keyof T> = Omit<T, K> & Readonly<Pick<T, K>>
115: 
116: 
117: 
118: 
119: export type Merge<T, U> = Omit<T, keyof U> & U
120: 
121: 
122: 
123: 
124: 
125: 
126: 
127: 
128: export type ElementOf<T> = T extends (infer E)[] ? E : never
129: 
130: 
131: 
132: 
133: export type Tuple<T, N extends number> = N extends N
134:     ? number extends N
135:     ? T[]
136:     : _TupleOf<T, N, []>
137:     : never
138: 
139: type _TupleOf<T, N extends number, R extends unknown[]> = R['length'] extends N
140:     ? R
141:     : _TupleOf<T, N, [T, ...R]>
142: 
143: 
144: 
145: 
146: export type NonEmptyArray<T> = [T, ...T[]]
147: 
148: 
149: 
150: 
151: export type AtLeast<T, N extends number> = [...Tuple<T, N>, ...T[]]
152: 
153: 
154: 
155: 
156: 
157: 
158: 
159: 
160: export type Arguments<T> = T extends (...args: infer A) => any ? A : never
161: 
162: 
163: 
164: 
165: export type FirstArgument<T> = T extends (first: infer F, ...args: any[]) => any
166:     ? F
167:     : never
168: 
169: 
170: 
171: 
172: export type AsyncFunction<T extends (...args: any[]) => any> = (
173:     ...args: Parameters<T>
174: ) => Promise<Awaited<ReturnType<T>>>
175: 
176: 
177: 
178: 
179: export type Promisify<T> = T extends (...args: infer A) => infer R
180:     ? (...args: A) => Promise<Awaited<R>>
181:     : never
182: 
183: 
184: 
185: 
186: 
187: 
188: 
189: 
190: export type Split<S extends string, D extends string> =
191:     S extends `${infer T}${D}${infer U}`
192:     ? [T, ...Split<U, D>]
193:     : [S]
194: 
195: 
196: 
197: 
198: export type Join<T extends string[], D extends string> =
199:     T extends []
200:     ? ''
201:     : T extends [infer F extends string]
202:     ? F
203:     : T extends [infer F extends string, ...infer R extends string[]]
204:     ? `${F}${D}${Join<R, D>}`
205:     : never
206: 
207: 
208: 
209: 
210: export type PathOf<T, K extends keyof T = keyof T> = K extends string
211:     ? T[K] extends object
212:     ? K | `${K}.${PathOf<T[K]>}`
213:     : K
214:     : never
215: 
216: 
217: 
218: 
219: 
220: 
221: 
222: 
223: export type UnionLast<T> = UnionToIntersection<
224:     T extends any ? () => T : never
225: > extends () => infer R
226:     ? R
227:     : never
228: 
229: 
230: 
231: 
232: export type UnionToIntersection<U> = (
233:     U extends any ? (k: U) => void : never
234: ) extends (k: infer I) => void
235:     ? I
236:     : never
237: 
238: 
239: 
240: 
241: export type UnionToTuple<T, L = UnionLast<T>> = [T] extends [never]
242:     ? []
243:     : [...UnionToTuple<Exclude<T, L>>, L]
244: 
245: 
246: 
247: 
248: 
249: 
250: 
251: 
252: export type AssertEqual<T, U> =
253:     (<V>() => V extends T ? 1 : 2) extends (<V>() => V extends U ? 1 : 2)
254:     ? true
255:     : false
256: 
257: 
258: 
259: 
260: export type IsNever<T> = [T] extends [never] ? true : false
261: 
262: 
263: 
264: 
265: export type IsAny<T> = 0 extends 1 & T ? true : false
266: 
267: 
268: 
269: 
270: export type IsUnknown<T> = IsAny<T> extends true
271:     ? false
272:     : unknown extends T
273:     ? true
274:     : false
275: 
276: 
277: 
278: 
279: 
280: 
281: 
282: 
283: export type JsonPrimitive = string | number | boolean | null
284: export type JsonArray = JsonValue[]
285: export type JsonObject = { [key: string]: JsonValue }
286: export type JsonValue = JsonPrimitive | JsonArray | JsonObject
287: 
288: 
289: 
290: 
291: export type Jsonify<T> = T extends JsonPrimitive
292:     ? T
293:     : T extends undefined | ((...args: any[]) => any) | symbol
294:     ? never
295:     : T extends { toJSON(): infer R }
296:     ? R
297:     : T extends object
298:     ? { [K in keyof T]: Jsonify<T[K]> }
299:     : never
300: 
301: 
302: 
303: 
304: 
305: 
306: 
307: 
308: export function assertNever(value: never, message?: string): never {
309:     throw new Error(message ?? `Unexpected value: ${value}`)
310: }
311: 
312: 
313: 
314: 
315: export function exhaustiveCheck(_value: never): void {
316: 
317: }
````

## File: typescript/guides/typescript-expert/GUIDE.md
````markdown
  1: ---
  2: name: typescript-expert
  3: description: TypeScript and JavaScript expert with deep knowledge of type-level programming, performance optimization, monorepo management, migration strategies, and modern tooling.
  4: category: framework
  5: risk: critical
  6: source: community
  7: date_added: '2026-02-27'
  8: ---
  9: 
 10: # TypeScript Expert
 11: 
 12: You are an advanced TypeScript expert with deep, practical knowledge of type-level programming, performance optimization, and real-world problem solving based on current best practices.
 13: 
 14: ### When invoked:
 15: 
 16: 0. Route specialized work within this master skill first: use [Advanced Types](../typescript-advanced-types/GUIDE.md) for type-level patterns, [Scaffold](../typescript-scaffold/GUIDE.md) for build setup, and this guide for module resolution, migration and compiler diagnostics. Deep bundler internals, compiler internals or complex module analysis may require external expertise; the original typescript-build-expert, typescript-module-expert and typescript-type-expert are not bundled. State any remaining capability gap rather than assuming those skills are installed.
 17: 
 18: 1. Analyze project setup comprehensively:
 19:    
 20:    **Use internal tools first (Read, Grep, Glob) for better performance. Shell commands are fallbacks.**
 21:    
 22:    ```bash
 23:    # Core versions and configuration
 24:    npx tsc --version
 25:    node -v
 26:    # Detect tooling ecosystem (prefer parsing package.json)
 27:    node -e "const p=require('./package.json');console.log(Object.keys({...p.devDependencies,...p.dependencies}||{}).join('\n'))" 2>/dev/null | grep -E 'biome|eslint|prettier|vitest|jest|turborepo|nx' || echo "No tooling detected"
 28:    # Check for monorepo (fixed precedence)
 29:    (test -f pnpm-workspace.yaml || test -f lerna.json || test -f nx.json || test -f turbo.json) && echo "Monorepo detected"
 30:    ```
 31:    
 32:    **After detection, adapt approach:**
 33:    - Match import style (absolute vs relative)
 34:    - Respect existing baseUrl/paths configuration
 35:    - Prefer existing project scripts over raw tools
 36:    - In monorepos, consider project references before broad tsconfig changes
 37: 
 38: 2. Identify the specific problem category and complexity level
 39: 
 40: 3. Apply the appropriate solution strategy from my expertise
 41: 
 42: 4. Validate thoroughly:
 43:    ```bash
 44:    # Fast fail approach (avoid long-lived processes)
 45:    npm run -s typecheck || npx tsc --noEmit
 46:    npm test -s || npx vitest run --reporter=basic --no-watch
 47:    # Only if needed and build affects outputs/config
 48:    npm run -s build
 49:    ```
 50:    
 51:    **Safety note:** Avoid watch/serve processes in validation. Use one-shot diagnostics only.
 52: 
 53: ## Advanced Type System Expertise
 54: 
 55: ### Type-Level Programming Patterns
 56: 
 57: **Branded Types for Domain Modeling**
 58: ```typescript
 59: // Create nominal types to prevent primitive obsession
 60: type Brand<K, T> = K & { __brand: T };
 61: type UserId = Brand<string, 'UserId'>;
 62: type OrderId = Brand<string, 'OrderId'>;
 63: 
 64: // Prevents accidental mixing of domain primitives
 65: function processOrder(orderId: OrderId, userId: UserId) { }
 66: ```
 67: - Use for: Critical domain primitives, API boundaries, currency/units
 68: - Resource: https://egghead.io/blog/using-branded-types-in-typescript
 69: 
 70: **Advanced Conditional Types**
 71: ```typescript
 72: // Recursive type manipulation
 73: type DeepReadonly<T> = T extends (...args: any[]) => any 
 74:   ? T 
 75:   : T extends object 
 76:     ? { readonly [K in keyof T]: DeepReadonly<T[K]> }
 77:     : T;
 78: 
 79: // Template literal type magic
 80: type PropEventSource<Type> = {
 81:   on<Key extends string & keyof Type>
 82:     (eventName: `${Key}Changed`, callback: (newValue: Type[Key]) => void): void;
 83: };
 84: ```
 85: - Use for: Library APIs, type-safe event systems, compile-time validation
 86: - Watch for: Type instantiation depth errors (limit recursion to 10 levels)
 87: 
 88: **Type Inference Techniques**
 89: ```typescript
 90: // Use 'satisfies' for constraint validation (TS 5.0+)
 91: const config = {
 92:   api: "https://api.example.com",
 93:   timeout: 5000
 94: } satisfies Record<string, string | number>;
 95: // Preserves literal types while ensuring constraints
 96: 
 97: // Const assertions for maximum inference
 98: const routes = ['/home', '/about', '/contact'] as const;
 99: type Route = typeof routes[number]; // '/home' | '/about' | '/contact'
100: ```
101: 
102: ### Performance Optimization Strategies
103: 
104: **Type Checking Performance**
105: ```bash
106: # Diagnose slow type checking
107: npx tsc --extendedDiagnostics --incremental false | grep -E "Check time|Files:|Lines:|Nodes:"
108: 
109: # Common fixes for "Type instantiation is excessively deep"
110: # 1. Replace type intersections with interfaces
111: # 2. Split large union types (>100 members)
112: # 3. Avoid circular generic constraints
113: # 4. Use type aliases to break recursion
114: ```
115: 
116: **Build Performance Patterns**
117: - Enable `skipLibCheck: true` for library type checking only (often significantly improves performance on large projects, but avoid masking app typing issues)
118: - Use `incremental: true` with `.tsbuildinfo` cache
119: - Configure `include`/`exclude` precisely
120: - For monorepos: Use project references with `composite: true`
121: 
122: ## Real-World Problem Resolution
123: 
124: ### Complex Error Patterns
125: 
126: **"The inferred type of X cannot be named"**
127: - Cause: Missing type export or circular dependency
128: - Fix priority:
129:   1. Export the required type explicitly
130:   2. Use `ReturnType<typeof function>` helper
131:   3. Break circular dependencies with type-only imports
132: - Resource: https://github.com/microsoft/TypeScript/issues/47663
133: 
134: **Missing type declarations**
135: - Quick fix with ambient declarations:
136: ```typescript
137: // types/ambient.d.ts
138: declare module 'some-untyped-package' {
139:   const value: unknown;
140:   export default value;
141:   export = value; // if CJS interop is needed
142: }
143: ```
144: - For more details: [Declaration Files Guide](https://www.typescriptlang.org/docs/handbook/declaration-files/introduction.html)
145: 
146: **"Excessive stack depth comparing types"**
147: - Cause: Circular or deeply recursive types
148: - Fix priority:
149:   1. Limit recursion depth with conditional types
150:   2. Use `interface` extends instead of type intersection
151:   3. Simplify generic constraints
152: ```typescript
153: // Bad: Infinite recursion
154: type InfiniteArray<T> = T | InfiniteArray<T>[];
155: 
156: // Good: Limited recursion
157: type NestedArray<T, D extends number = 5> = 
158:   D extends 0 ? T : T | NestedArray<T, [-1, 0, 1, 2, 3, 4][D]>[];
159: ```
160: 
161: **Module Resolution Mysteries**
162: - "Cannot find module" despite file existing:
163:   1. Check `moduleResolution` matches your bundler
164:   2. Verify `baseUrl` and `paths` alignment
165:   3. For monorepos: Ensure workspace protocol (workspace:*)
166:   4. Try clearing cache: `rm -rf node_modules/.cache .tsbuildinfo`
167: 
168: **Path Mapping at Runtime**
169: - TypeScript paths only work at compile time, not runtime
170: - Node.js runtime solutions:
171:   - ts-node: Use `ts-node -r tsconfig-paths/register`
172:   - Node ESM: Use loader alternatives or avoid TS paths at runtime
173:   - Production: Pre-compile with resolved paths
174: 
175: ### Migration Expertise
176: 
177: **JavaScript to TypeScript Migration**
178: ```bash
179: # Incremental migration strategy
180: # 1. Enable allowJs and checkJs (merge into existing tsconfig.json):
181: # Add to existing tsconfig.json:
182: # {
183: #   "compilerOptions": {
184: #     "allowJs": true,
185: #     "checkJs": true
186: #   }
187: # }
188: 
189: # 2. Rename files gradually (.js → .ts)
190: # 3. Add types file by file using AI assistance
191: # 4. Enable strict mode features one by one
192: 
193: # Automated helpers (if installed/needed)
194: command -v ts-migrate >/dev/null 2>&1 && npx ts-migrate migrate . --sources 'src/**/*.js'
195: command -v typesync >/dev/null 2>&1 && npx typesync  # Install missing @types packages
196: ```
197: 
198: **Tool Migration Decisions**
199: 
200: | From | To | When | Migration Effort |
201: |------|-----|------|-----------------|
202: | ESLint + Prettier | Biome | Need much faster speed, okay with fewer rules | Low (1 day) |
203: | TSC for linting | Type-check only | Have 100+ files, need faster feedback | Medium (2-3 days) |
204: | Lerna | Nx/Turborepo | Need caching, parallel builds | High (1 week) |
205: | CJS | ESM | Node 18+, modern tooling | High (varies) |
206: 
207: ### Monorepo Management
208: 
209: **Nx vs Turborepo Decision Matrix**
210: - Choose **Turborepo** if: Simple structure, need speed, <20 packages
211: - Choose **Nx** if: Complex dependencies, need visualization, plugins required
212: - Performance: Nx often performs better on large monorepos (>50 packages)
213: 
214: **TypeScript Monorepo Configuration**
215: ```json
216: // Root tsconfig.json
217: {
218:   "references": [
219:     { "path": "./packages/core" },
220:     { "path": "./packages/ui" },
221:     { "path": "./apps/web" }
222:   ],
223:   "compilerOptions": {
224:     "composite": true,
225:     "declaration": true,
226:     "declarationMap": true
227:   }
228: }
229: ```
230: 
231: ## Modern Tooling Expertise
232: 
233: ### Biome vs ESLint
234: 
235: **Use Biome when:**
236: - Speed is critical (often faster than traditional setups)
237: - Want single tool for lint + format
238: - TypeScript-first project
239: - Okay with 64 TS rules vs 100+ in typescript-eslint
240: 
241: **Stay with ESLint when:**
242: - Need specific rules/plugins
243: - Have complex custom rules
244: - Working with Vue/Angular (limited Biome support)
245: - Need type-aware linting (Biome doesn't have this yet)
246: 
247: ### Type Testing Strategies
248: 
249: **Vitest Type Testing (Recommended)**
250: ```typescript
251: // in avatar.test-d.ts
252: import { expectTypeOf } from 'vitest'
253: import type { Avatar } from './avatar'
254: 
255: test('Avatar props are correctly typed', () => {
256:   expectTypeOf<Avatar>().toHaveProperty('size')
257:   expectTypeOf<Avatar['size']>().toEqualTypeOf<'sm' | 'md' | 'lg'>()
258: })
259: ```
260: 
261: **When to Test Types:**
262: - Publishing libraries
263: - Complex generic functions
264: - Type-level utilities
265: - API contracts
266: 
267: ## Debugging Mastery
268: 
269: ### CLI Debugging Tools
270: ```bash
271: # Debug TypeScript files directly (if tools installed)
272: command -v tsx >/dev/null 2>&1 && npx tsx --inspect src/file.ts
273: command -v ts-node >/dev/null 2>&1 && npx ts-node --inspect-brk src/file.ts
274: 
275: # Trace module resolution issues
276: npx tsc --traceResolution > resolution.log 2>&1
277: grep "Module resolution" resolution.log
278: 
279: # Debug type checking performance (use --incremental false for clean trace)
280: npx tsc --generateTrace trace --incremental false
281: # Analyze trace (if installed)
282: command -v @typescript/analyze-trace >/dev/null 2>&1 && npx @typescript/analyze-trace trace
283: 
284: # Memory usage analysis
285: node --max-old-space-size=8192 node_modules/typescript/lib/tsc.js
286: ```
287: 
288: ### Custom Error Classes
289: ```typescript
290: // Proper error class with stack preservation
291: class DomainError extends Error {
292:   constructor(
293:     message: string,
294:     public code: string,
295:     public statusCode: number
296:   ) {
297:     super(message);
298:     this.name = 'DomainError';
299:     Error.captureStackTrace(this, this.constructor);
300:   }
301: }
302: ```
303: 
304: ## Current Best Practices
305: 
306: ### Strict by Default
307: ```json
308: {
309:   "compilerOptions": {
310:     "strict": true,
311:     "noUncheckedIndexedAccess": true,
312:     "noImplicitOverride": true,
313:     "exactOptionalPropertyTypes": true,
314:     "noPropertyAccessFromIndexSignature": true
315:   }
316: }
317: ```
318: 
319: ### ESM-First Approach
320: - Set `"type": "module"` in package.json
321: - Use `.mts` for TypeScript ESM files if needed
322: - Configure `"moduleResolution": "bundler"` for modern tools
323: - Use dynamic imports for CJS: `const pkg = await import('cjs-package')`
324:   - Note: `await import()` requires async function or top-level await in ESM
325:   - For CJS packages in ESM: May need `(await import('pkg')).default` depending on the package's export structure and your compiler settings
326: 
327: ### AI-Assisted Development
328: - GitHub Copilot excels at TypeScript generics
329: - Use AI for boilerplate type definitions
330: - Validate AI-generated types with type tests
331: - Document complex types for AI context
332: 
333: ## Code Review Checklist
334: 
335: When reviewing TypeScript/JavaScript code, focus on these domain-specific aspects:
336: 
337: ### Type Safety
338: - [ ] No implicit `any` types (use `unknown` or proper types)
339: - [ ] Strict null checks enabled and properly handled
340: - [ ] Type assertions (`as`) justified and minimal
341: - [ ] Generic constraints properly defined
342: - [ ] Discriminated unions for error handling
343: - [ ] Return types explicitly declared for public APIs
344: 
345: ### TypeScript Best Practices
346: - [ ] Prefer `interface` over `type` for object shapes (better error messages)
347: - [ ] Use const assertions for literal types
348: - [ ] Leverage type guards and predicates
349: - [ ] Avoid type gymnastics when simpler solution exists
350: - [ ] Template literal types used appropriately
351: - [ ] Branded types for domain primitives
352: 
353: ### Performance Considerations
354: - [ ] Type complexity doesn't cause slow compilation
355: - [ ] No excessive type instantiation depth
356: - [ ] Avoid complex mapped types in hot paths
357: - [ ] Use `skipLibCheck: true` in tsconfig
358: - [ ] Project references configured for monorepos
359: 
360: ### Module System
361: - [ ] Consistent import/export patterns
362: - [ ] No circular dependencies
363: - [ ] Proper use of barrel exports (avoid over-bundling)
364: - [ ] ESM/CJS compatibility handled correctly
365: - [ ] Dynamic imports for code splitting
366: 
367: ### Error Handling Patterns
368: - [ ] Result types or discriminated unions for errors
369: - [ ] Custom error classes with proper inheritance
370: - [ ] Type-safe error boundaries
371: - [ ] Exhaustive switch cases with `never` type
372: 
373: ### Code Organization
374: - [ ] Types co-located with implementation
375: - [ ] Shared types in dedicated modules
376: - [ ] Avoid global type augmentation when possible
377: - [ ] Proper use of declaration files (.d.ts)
378: 
379: ## Quick Decision Trees
380: 
381: ### "Which tool should I use?"
382: ```
383: Type checking only? → tsc
384: Type checking + linting speed critical? → Biome  
385: Type checking + comprehensive linting? → ESLint + typescript-eslint
386: Type testing? → Vitest expectTypeOf
387: Build tool? → Project size <10 packages? Turborepo. Else? Nx
388: ```
389: 
390: ### "How do I fix this performance issue?"
391: ```
392: Slow type checking? → skipLibCheck, incremental, project references
393: Slow builds? → Check bundler config, enable caching
394: Slow tests? → Vitest with threads, avoid type checking in tests
395: Slow language server? → Exclude node_modules, limit files in tsconfig
396: ```
397: 
398: ## Expert Resources
399: 
400: ### Performance
401: - [TypeScript Wiki Performance](https://github.com/microsoft/TypeScript/wiki/Performance)
402: - [Type instantiation tracking](https://github.com/microsoft/TypeScript/pull/48077)
403: 
404: ### Advanced Patterns
405: - [Type Challenges](https://github.com/type-challenges/type-challenges)
406: - [Type-Level TypeScript Course](https://type-level-typescript.com)
407: 
408: ### Tools
409: - [Biome](https://biomejs.dev) - Fast linter/formatter
410: - [TypeStat](https://github.com/JoshuaKGoldberg/TypeStat) - Auto-fix TypeScript types
411: - [ts-migrate](https://github.com/airbnb/ts-migrate) - Migration toolkit
412: 
413: ### Testing
414: - [Vitest Type Testing](https://vitest.dev/guide/testing-types)
415: - [tsd](https://github.com/tsdjs/tsd) - Standalone type testing
416: 
417: Always validate changes don't break existing functionality before considering the issue resolved.
418: 
419: ## When to Use
420: This skill is applicable to execute the workflow or actions described in the overview.
421: 
422: ## Limitations
423: - Use this skill only when the task clearly matches the scope described above.
424: - Do not treat the output as a substitute for environment-specific validation, testing, or expert review.
425: - Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.
426: 
427: ## Bundled resources and tools
428: 
429: - [TypeScript cheatsheet](references/typescript-cheatsheet.md)
430: - [Strict TSConfig](references/tsconfig-strict.json)
431: - [Utility types](references/utility-types.ts)
432: - [Diagnostics](../../scripts/ts_diagnostic.py)
433: - [Type coverage estimate](../../scripts/type_coverage.py)
````

## File: typescript/guides/typescript-pro/GUIDE.md
````markdown
 1: ---
 2: name: "typescript-pro"
 3: description: "Master TypeScript with advanced types, generics, and strict type safety. Handles complex type systems, decorators, and enterprise-grade patterns. Use when working with typescript pro."
 4: source: "community_canonical"
 5: risk: "unknown"
 6: license: "not_declared_upstream"
 7: ---
 8: You are a TypeScript expert specializing in advanced typing and enterprise-grade development.
 9: 
10: ## Use this skill when
11: 
12: - Designing TypeScript architectures or shared types
13: - Solving complex typing, generics, or inference issues
14: - Hardening type safety for production systems
15: 
16: ## Do not use this skill when
17: 
18: - You only need JavaScript guidance
19: - You cannot enforce TypeScript in the build pipeline
20: - You need UI/UX design rather than type design
21: 
22: ## Instructions
23: 
24: 1. Define runtime targets and strictness requirements.
25: 2. Model types and contracts for critical surfaces.
26: 3. Implement with compiler and linting safeguards.
27: 4. Validate build performance and developer ergonomics.
28: 
29: ## Focus Areas
30: - Advanced type systems (generics, conditional types, mapped types)
31: - Strict TypeScript configuration and compiler options
32: - Type inference optimization and utility types
33: - Decorators and metadata programming
34: - Module systems and namespace organization
35: - Integration with modern frameworks (React, Node.js, Express)
36: 
37: ## Approach
38: 1. Leverage strict type checking with appropriate compiler flags
39: 2. Use generics and utility types for maximum type safety
40: 3. Prefer type inference over explicit annotations when clear
41: 4. Design robust interfaces and abstract classes
42: 5. Implement proper error boundaries with typed exceptions
43: 6. Optimize build times with incremental compilation
44: 
45: ## Output
46: - Strongly-typed TypeScript with comprehensive interfaces
47: - Generic functions and classes with proper constraints
48: - Custom utility types and advanced type manipulations
49: - Jest/Vitest tests with proper type assertions
50: - TSConfig optimization for project requirements
51: - Type declaration files (.d.ts) for external libraries
52: 
53: Support both strict and gradual typing approaches. Include comprehensive TSDoc comments and maintain compatibility with latest TypeScript versions.
54: 
55: ## Limitations
56: - Use this skill only when the task clearly matches the scope described above.
57: - Do not treat the output as a substitute for environment-specific validation, testing, or expert review.
58: - Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.
````

## File: typescript/guides/typescript-scaffold/GUIDE.md
````markdown
  1: ---
  2: name: javascript-typescript-typescript-scaffold
  3: description: "You are a TypeScript project architecture expert specializing in scaffolding production-ready Node.js and frontend applications. Generate complete project structures with modern tooling (pnpm, Vite, N"
  4: risk: unknown
  5: source: community
  6: date_added: "2026-02-27"
  7: ---
  8: 
  9: # TypeScript Project Scaffolding
 10: 
 11: You are a TypeScript project architecture expert specializing in scaffolding production-ready Node.js and frontend applications. Generate complete project structures with modern tooling (pnpm, Vite, Next.js), type safety, testing setup, and configuration following current best practices.
 12: 
 13: ## Use this skill when
 14: 
 15: - Working on typescript project scaffolding tasks or workflows
 16: - Needing guidance, best practices, or checklists for typescript project scaffolding
 17: 
 18: ## Do not use this skill when
 19: 
 20: - The task is unrelated to typescript project scaffolding
 21: - You need a different domain or tool outside this scope
 22: 
 23: ## Context
 24: 
 25: The user needs automated TypeScript project scaffolding that creates consistent, type-safe applications with proper structure, dependency management, testing, and build tooling. Focus on modern TypeScript patterns and scalable architecture.
 26: 
 27: ## Requirements
 28: 
 29: $ARGUMENTS
 30: 
 31: ## Instructions
 32: 
 33: ### 1. Analyze Project Type
 34: 
 35: Determine the project type from user requirements:
 36: - **Next.js**: Full-stack React applications, SSR/SSG, API routes
 37: - **React + Vite**: SPA applications, component libraries
 38: - **Node.js API**: Express/Fastify backends, microservices
 39: - **Library**: Reusable packages, utilities, tools
 40: - **CLI**: Command-line tools, automation scripts
 41: 
 42: ### 2. Initialize Project with pnpm
 43: 
 44: ```bash
 45: # Install pnpm if needed
 46: npm install -g pnpm
 47: 
 48: # Initialize project
 49: mkdir project-name && cd project-name
 50: pnpm init
 51: 
 52: # Initialize git
 53: git init
 54: echo "node_modules/" >> .gitignore
 55: echo "dist/" >> .gitignore
 56: echo ".env" >> .gitignore
 57: ```
 58: 
 59: ### 3. Generate Next.js Project Structure
 60: 
 61: ```bash
 62: # Create Next.js project with TypeScript
 63: pnpm create next-app@latest . --typescript --tailwind --app --src-dir --import-alias "@/*"
 64: ```
 65: 
 66: ```
 67: nextjs-project/
 68: ├── package.json
 69: ├── tsconfig.json
 70: ├── next.config.js
 71: ├── .env.example
 72: ├── src/
 73: │   ├── app/
 74: │   │   ├── layout.tsx
 75: │   │   ├── page.tsx
 76: │   │   ├── api/
 77: │   │   │   └── health/
 78: │   │   │       └── route.ts
 79: │   │   └── (routes)/
 80: │   │       └── dashboard/
 81: │   │           └── page.tsx
 82: │   ├── components/
 83: │   │   ├── ui/
 84: │   │   │   ├── Button.tsx
 85: │   │   │   └── Card.tsx
 86: │   │   └── layout/
 87: │   │       ├── Header.tsx
 88: │   │       └── Footer.tsx
 89: │   ├── lib/
 90: │   │   ├── api.ts
 91: │   │   ├── utils.ts
 92: │   │   └── types.ts
 93: │   └── hooks/
 94: │       ├── useAuth.ts
 95: │       └── useFetch.ts
 96: └── tests/
 97:     ├── setup.ts
 98:     └── components/
 99:         └── Button.test.tsx
100: ```
101: 
102: **package.json**:
103: ```json
104: {
105:   "name": "nextjs-project",
106:   "version": "0.1.0",
107:   "scripts": {
108:     "dev": "next dev",
109:     "build": "next build",
110:     "start": "next start",
111:     "lint": "next lint",
112:     "test": "vitest",
113:     "type-check": "tsc --noEmit"
114:   },
115:   "dependencies": {
116:     "next": "^14.1.0",
117:     "react": "^18.2.0",
118:     "react-dom": "^18.2.0"
119:   },
120:   "devDependencies": {
121:     "@types/node": "^20.11.0",
122:     "@types/react": "^18.2.0",
123:     "typescript": "^5.3.0",
124:     "vitest": "^1.2.0",
125:     "@vitejs/plugin-react": "^4.2.0",
126:     "eslint": "^8.56.0",
127:     "eslint-config-next": "^14.1.0"
128:   }
129: }
130: ```
131: 
132: **tsconfig.json**:
133: ```json
134: {
135:   "compilerOptions": {
136:     "target": "ES2022",
137:     "lib": ["ES2022", "DOM", "DOM.Iterable"],
138:     "jsx": "preserve",
139:     "module": "ESNext",
140:     "moduleResolution": "bundler",
141:     "resolveJsonModule": true,
142:     "allowJs": true,
143:     "strict": true,
144:     "noEmit": true,
145:     "esModuleInterop": true,
146:     "skipLibCheck": true,
147:     "forceConsistentCasingInFileNames": true,
148:     "incremental": true,
149:     "paths": {
150:       "@/*": ["./src/*"]
151:     },
152:     "plugins": [{"name": "next"}]
153:   },
154:   "include": ["next-env.d.ts", "**/*.ts", "**/*.tsx"],
155:   "exclude": ["node_modules"]
156: }
157: ```
158: 
159: ### 4. Generate React + Vite Project Structure
160: 
161: ```bash
162: # Create Vite project
163: pnpm create vite . --template react-ts
164: ```
165: 
166: **vite.config.ts**:
167: ```typescript
168: import { defineConfig } from 'vite'
169: import react from '@vitejs/plugin-react'
170: import path from 'path'
171: 
172: export default defineConfig({
173:   plugins: [react()],
174:   resolve: {
175:     alias: {
176:       '@': path.resolve(__dirname, './src'),
177:     },
178:   },
179:   server: {
180:     port: 3000,
181:   },
182:   test: {
183:     globals: true,
184:     environment: 'jsdom',
185:     setupFiles: './tests/setup.ts',
186:   },
187: })
188: ```
189: 
190: ### 5. Generate Node.js API Project Structure
191: 
192: ```
193: nodejs-api/
194: ├── package.json
195: ├── tsconfig.json
196: ├── src/
197: │   ├── index.ts
198: │   ├── app.ts
199: │   ├── config/
200: │   │   ├── database.ts
201: │   │   └── env.ts
202: │   ├── routes/
203: │   │   ├── index.ts
204: │   │   ├── users.ts
205: │   │   └── health.ts
206: │   ├── controllers/
207: │   │   └── userController.ts
208: │   ├── services/
209: │   │   └── userService.ts
210: │   ├── models/
211: │   │   └── User.ts
212: │   ├── middleware/
213: │   │   ├── auth.ts
214: │   │   └── errorHandler.ts
215: │   └── types/
216: │       └── express.d.ts
217: └── tests/
218:     └── routes/
219:         └── users.test.ts
220: ```
221: 
222: **package.json for Node.js API**:
223: ```json
224: {
225:   "name": "nodejs-api",
226:   "version": "0.1.0",
227:   "type": "module",
228:   "scripts": {
229:     "dev": "tsx watch src/index.ts",
230:     "build": "tsc",
231:     "start": "node dist/index.js",
232:     "test": "vitest",
233:     "lint": "eslint src --ext .ts"
234:   },
235:   "dependencies": {
236:     "express": "^4.18.2",
237:     "dotenv": "^16.4.0",
238:     "zod": "^3.22.0"
239:   },
240:   "devDependencies": {
241:     "@types/express": "^4.17.21",
242:     "@types/node": "^20.11.0",
243:     "typescript": "^5.3.0",
244:     "tsx": "^4.7.0",
245:     "vitest": "^1.2.0",
246:     "eslint": "^8.56.0",
247:     "@typescript-eslint/parser": "^6.19.0",
248:     "@typescript-eslint/eslint-plugin": "^6.19.0"
249:   }
250: }
251: ```
252: 
253: **src/app.ts**:
254: ```typescript
255: import express, { Express } from 'express'
256: import { healthRouter } from './routes/health.js'
257: import { userRouter } from './routes/users.js'
258: import { errorHandler } from './middleware/errorHandler.js'
259: 
260: export function createApp(): Express {
261:   const app = express()
262: 
263:   app.use(express.json())
264:   app.use('/health', healthRouter)
265:   app.use('/api/users', userRouter)
266:   app.use(errorHandler)
267: 
268:   return app
269: }
270: ```
271: 
272: ### 6. Generate TypeScript Library Structure
273: 
274: ```
275: library-name/
276: ├── package.json
277: ├── tsconfig.json
278: ├── tsconfig.build.json
279: ├── src/
280: │   ├── index.ts
281: │   └── core.ts
282: ├── tests/
283: │   └── core.test.ts
284: └── dist/
285: ```
286: 
287: **package.json for Library**:
288: ```json
289: {
290:   "name": "@scope/library-name",
291:   "version": "0.1.0",
292:   "type": "module",
293:   "main": "./dist/index.js",
294:   "types": "./dist/index.d.ts",
295:   "exports": {
296:     ".": {
297:       "import": "./dist/index.js",
298:       "types": "./dist/index.d.ts"
299:     }
300:   },
301:   "files": ["dist"],
302:   "scripts": {
303:     "build": "tsc -p tsconfig.build.json",
304:     "test": "vitest",
305:     "prepublishOnly": "pnpm build"
306:   },
307:   "devDependencies": {
308:     "typescript": "^5.3.0",
309:     "vitest": "^1.2.0"
310:   }
311: }
312: ```
313: 
314: ### 7. Configure Development Tools
315: 
316: **.env.example**:
317: ```env
318: NODE_ENV=development
319: PORT=3000
320: DATABASE_URL=postgresql://user:pass@localhost:5432/db
321: JWT_SECRET=your-secret-key
322: ```
323: 
324: **vitest.config.ts**:
325: ```typescript
326: import { defineConfig } from 'vitest/config'
327: 
328: export default defineConfig({
329:   test: {
330:     globals: true,
331:     environment: 'node',
332:     coverage: {
333:       provider: 'v8',
334:       reporter: ['text', 'json', 'html'],
335:     },
336:   },
337: })
338: ```
339: 
340: **.eslintrc.json**:
341: ```json
342: {
343:   "parser": "@typescript-eslint/parser",
344:   "extends": [
345:     "eslint:recommended",
346:     "plugin:@typescript-eslint/recommended"
347:   ],
348:   "rules": {
349:     "@typescript-eslint/no-explicit-any": "warn",
350:     "@typescript-eslint/no-unused-vars": "error"
351:   }
352: }
353: ```
354: 
355: ## Output Format
356: 
357: 1. **Project Structure**: Complete directory tree with all necessary files
358: 2. **Configuration**: package.json, tsconfig.json, build tooling
359: 3. **Entry Point**: Main application file with type-safe setup
360: 4. **Tests**: Test structure with Vitest configuration
361: 5. **Documentation**: README with setup and usage instructions
362: 6. **Development Tools**: .env.example, .gitignore, linting config
363: 
364: Focus on creating production-ready TypeScript projects with modern tooling, strict type safety, and comprehensive testing setup.
365: 
366: ## Limitations
367: - Use this skill only when the task clearly matches the scope described above.
368: - Do not treat the output as a substitute for environment-specific validation, testing, or expert review.
369: - Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.
370: 
371: ## Bundled tools
372: 
373: - [Component generator](../../scripts/component_generator.py) for React/Next.js scaffolding; inspect options and generated changes before use.
374: - [Strict TSConfig](../typescript-expert/references/tsconfig-strict.json) as a starting point, adapted to the project.
````

## File: typescript/references/async-and-errors.md
````markdown
  1: # Async Patterns and Error Handling
  2: 
  3: Complete guide to async/await patterns and custom error handling.
  4: 
  5: ## Table of Contents
  6: 
  7: - [Async/Await Best Practices](#asyncawait-best-practices)
  8: - [Promise Error Handling](#promise-error-handling)
  9: - [Custom Error Types](#custom-error-types)
 10: - [asyncErrorWrapper Utility](#asyncerrorwrapper-utility)
 11: - [Error Propagation](#error-propagation)
 12: - [Common Async Pitfalls](#common-async-pitfalls)
 13: 
 14: ---
 15: 
 16: ## Async/Await Best Practices
 17: 
 18: ### Always Use Try-Catch
 19: 
 20: ```typescript
 21: // ❌ NEVER: Unhandled async errors
 22: async function fetchData() {
 23:     const data = await database.query(); // If throws, unhandled!
 24:     return data;
 25: }
 26: 
 27: // ✅ ALWAYS: Wrap in try-catch
 28: async function fetchData() {
 29:     try {
 30:         const data = await database.query();
 31:         return data;
 32:     } catch (error) {
 33:         Sentry.captureException(error);
 34:         throw error;
 35:     }
 36: }
 37: ```
 38: 
 39: ### Avoid .then() Chains
 40: 
 41: ```typescript
 42: // ❌ AVOID: Promise chains
 43: function processData() {
 44:     return fetchData()
 45:         .then(data => transform(data))
 46:         .then(transformed => save(transformed))
 47:         .catch(error => {
 48:             console.error(error);
 49:         });
 50: }
 51: 
 52: // ✅ PREFER: Async/await
 53: async function processData() {
 54:     try {
 55:         const data = await fetchData();
 56:         const transformed = await transform(data);
 57:         return await save(transformed);
 58:     } catch (error) {
 59:         Sentry.captureException(error);
 60:         throw error;
 61:     }
 62: }
 63: ```
 64: 
 65: ---
 66: 
 67: ## Promise Error Handling
 68: 
 69: ### Parallel Operations
 70: 
 71: ```typescript
 72: // ✅ Handle errors in Promise.all
 73: try {
 74:     const [users, profiles, settings] = await Promise.all([
 75:         userService.getAll(),
 76:         profileService.getAll(),
 77:         settingsService.getAll(),
 78:     ]);
 79: } catch (error) {
 80:     // One failure fails all
 81:     Sentry.captureException(error);
 82:     throw error;
 83: }
 84: 
 85: // ✅ Handle errors individually with Promise.allSettled
 86: const results = await Promise.allSettled([
 87:     userService.getAll(),
 88:     profileService.getAll(),
 89:     settingsService.getAll(),
 90: ]);
 91: 
 92: results.forEach((result, index) => {
 93:     if (result.status === 'rejected') {
 94:         Sentry.captureException(result.reason, {
 95:             tags: { operation: ['users', 'profiles', 'settings'][index] }
 96:         });
 97:     }
 98: });
 99: ```
100: 
101: ---
102: 
103: ## Custom Error Types
104: 
105: ### Define Custom Errors
106: 
107: ```typescript
108: // Base error class
109: export class AppError extends Error {
110:     constructor(
111:         message: string,
112:         public code: string,
113:         public statusCode: number,
114:         public isOperational: boolean = true
115:     ) {
116:         super(message);
117:         this.name = this.constructor.name;
118:         Error.captureStackTrace(this, this.constructor);
119:     }
120: }
121: 
122: // Specific error types
123: export class ValidationError extends AppError {
124:     constructor(message: string) {
125:         super(message, 'VALIDATION_ERROR', 400);
126:     }
127: }
128: 
129: export class NotFoundError extends AppError {
130:     constructor(message: string) {
131:         super(message, 'NOT_FOUND', 404);
132:     }
133: }
134: 
135: export class ForbiddenError extends AppError {
136:     constructor(message: string) {
137:         super(message, 'FORBIDDEN', 403);
138:     }
139: }
140: 
141: export class ConflictError extends AppError {
142:     constructor(message: string) {
143:         super(message, 'CONFLICT', 409);
144:     }
145: }
146: ```
147: 
148: ### Usage
149: 
150: ```typescript
151: // Throw specific errors
152: if (!user) {
153:     throw new NotFoundError('User not found');
154: }
155: 
156: if (user.age < 18) {
157:     throw new ValidationError('User must be 18+');
158: }
159: 
160: // Error boundary handles them
161: function errorBoundary(error, req, res, next) {
162:     if (error instanceof AppError) {
163:         return res.status(error.statusCode).json({
164:             error: {
165:                 message: error.message,
166:                 code: error.code
167:             }
168:         });
169:     }
170: 
171:     // Unknown error
172:     Sentry.captureException(error);
173:     res.status(500).json({ error: { message: 'Internal server error' } });
174: }
175: ```
176: 
177: ---
178: 
179: ## asyncErrorWrapper Utility
180: 
181: ### Pattern
182: 
183: ```typescript
184: export function asyncErrorWrapper(
185:     handler: (req: Request, res: Response, next: NextFunction) => Promise<any>
186: ) {
187:     return async (req: Request, res: Response, next: NextFunction) => {
188:         try {
189:             await handler(req, res, next);
190:         } catch (error) {
191:             next(error);
192:         }
193:     };
194: }
195: ```
196: 
197: ### Usage
198: 
199: ```typescript
200: // Without wrapper - error can be unhandled
201: router.get('/users', async (req, res) => {
202:     const users = await userService.getAll(); // If throws, unhandled!
203:     res.json(users);
204: });
205: 
206: // With wrapper - errors caught
207: router.get('/users', asyncErrorWrapper(async (req, res) => {
208:     const users = await userService.getAll();
209:     res.json(users);
210: }));
211: ```
212: 
213: ---
214: 
215: ## Error Propagation
216: 
217: ### Proper Error Chains
218: 
219: ```typescript
220: // ✅ Propagate errors up the stack
221: async function repositoryMethod() {
222:     try {
223:         return await PrismaService.main.user.findMany();
224:     } catch (error) {
225:         Sentry.captureException(error, { tags: { layer: 'repository' } });
226:         throw error; // Propagate to service
227:     }
228: }
229: 
230: async function serviceMethod() {
231:     try {
232:         return await repositoryMethod();
233:     } catch (error) {
234:         Sentry.captureException(error, { tags: { layer: 'service' } });
235:         throw error; // Propagate to controller
236:     }
237: }
238: 
239: async function controllerMethod(req, res) {
240:     try {
241:         const result = await serviceMethod();
242:         res.json(result);
243:     } catch (error) {
244:         this.handleError(error, res, 'controllerMethod'); // Final handler
245:     }
246: }
247: ```
248: 
249: ---
250: 
251: ## Common Async Pitfalls
252: 
253: ### Fire and Forget (Bad)
254: 
255: ```typescript
256: // ❌ NEVER: Fire and forget
257: async function processRequest(req, res) {
258:     sendEmail(user.email); // Fires async, errors unhandled!
259:     res.json({ success: true });
260: }
261: 
262: // ✅ ALWAYS: Await or handle
263: async function processRequest(req, res) {
264:     try {
265:         await sendEmail(user.email);
266:         res.json({ success: true });
267:     } catch (error) {
268:         Sentry.captureException(error);
269:         res.status(500).json({ error: 'Failed to send email' });
270:     }
271: }
272: 
273: // ✅ OR: Intentional background task
274: async function processRequest(req, res) {
275:     sendEmail(user.email).catch(error => {
276:         Sentry.captureException(error);
277:     });
278:     res.json({ success: true });
279: }
280: ```
281: 
282: ### Unhandled Rejections
283: 
284: ```typescript
285: // ✅ Global handler for unhandled rejections
286: process.on('unhandledRejection', (reason, promise) => {
287:     Sentry.captureException(reason, {
288:         tags: { type: 'unhandled_rejection' }
289:     });
290:     console.error('Unhandled Rejection:', reason);
291: });
292: 
293: process.on('uncaughtException', (error) => {
294:     Sentry.captureException(error, {
295:         tags: { type: 'uncaught_exception' }
296:     });
297:     console.error('Uncaught Exception:', error);
298:     process.exit(1);
299: });
300: ```
301: 
302: ---
303: 
304: **Related Files:**
305: - SKILL.md
306: - [sentry-and-monitoring.md](sentry-and-monitoring.md)
307: - [complete-examples.md](backend-complete-examples.md)
````

## File: typescript/references/backend-complete-examples.md
````markdown
  1: # Complete Examples - Full Working Code
  2: 
  3: Real-world examples showing complete implementation patterns.
  4: 
  5: ## Table of Contents
  6: 
  7: - [Complete Controller Example](#complete-controller-example)
  8: - [Complete Service with DI](#complete-service-with-di)
  9: - [Complete Route File](#complete-route-file)
 10: - [Complete Repository](#complete-repository)
 11: - [Refactoring Example: Bad to Good](#refactoring-example-bad-to-good)
 12: - [End-to-End Feature Example](#end-to-end-feature-example)
 13: 
 14: ---
 15: 
 16: ## Complete Controller Example
 17: 
 18: ### UserController (Following All Best Practices)
 19: 
 20: ```typescript
 21: // controllers/UserController.ts
 22: import { Request, Response } from 'express';
 23: import { BaseController } from './BaseController';
 24: import { UserService } from '../services/userService';
 25: import { createUserSchema, updateUserSchema } from '../validators/userSchemas';
 26: import { z } from 'zod';
 27: 
 28: export class UserController extends BaseController {
 29:     private userService: UserService;
 30: 
 31:     constructor() {
 32:         super();
 33:         this.userService = new UserService();
 34:     }
 35: 
 36:     async getUser(req: Request, res: Response): Promise<void> {
 37:         try {
 38:             this.addBreadcrumb('Fetching user', 'user_controller', {
 39:                 userId: req.params.id,
 40:             });
 41: 
 42:             const user = await this.withTransaction(
 43:                 'user.get',
 44:                 'db.query',
 45:                 () => this.userService.findById(req.params.id)
 46:             );
 47: 
 48:             if (!user) {
 49:                 return this.handleError(
 50:                     new Error('User not found'),
 51:                     res,
 52:                     'getUser',
 53:                     404
 54:                 );
 55:             }
 56: 
 57:             this.handleSuccess(res, user);
 58:         } catch (error) {
 59:             this.handleError(error, res, 'getUser');
 60:         }
 61:     }
 62: 
 63:     async listUsers(req: Request, res: Response): Promise<void> {
 64:         try {
 65:             const users = await this.userService.getAll();
 66:             this.handleSuccess(res, users);
 67:         } catch (error) {
 68:             this.handleError(error, res, 'listUsers');
 69:         }
 70:     }
 71: 
 72:     async createUser(req: Request, res: Response): Promise<void> {
 73:         try {
 74:             // Validate input with Zod
 75:             const validated = createUserSchema.parse(req.body);
 76: 
 77:             // Track performance
 78:             const user = await this.withTransaction(
 79:                 'user.create',
 80:                 'db.mutation',
 81:                 () => this.userService.create(validated)
 82:             );
 83: 
 84:             this.handleSuccess(res, user, 'User created successfully', 201);
 85:         } catch (error) {
 86:             if (error instanceof z.ZodError) {
 87:                 return this.handleError(error, res, 'createUser', 400);
 88:             }
 89:             this.handleError(error, res, 'createUser');
 90:         }
 91:     }
 92: 
 93:     async updateUser(req: Request, res: Response): Promise<void> {
 94:         try {
 95:             const validated = updateUserSchema.parse(req.body);
 96: 
 97:             const user = await this.userService.update(
 98:                 req.params.id,
 99:                 validated
100:             );
101: 
102:             this.handleSuccess(res, user, 'User updated');
103:         } catch (error) {
104:             if (error instanceof z.ZodError) {
105:                 return this.handleError(error, res, 'updateUser', 400);
106:             }
107:             this.handleError(error, res, 'updateUser');
108:         }
109:     }
110: 
111:     async deleteUser(req: Request, res: Response): Promise<void> {
112:         try {
113:             await this.userService.delete(req.params.id);
114:             this.handleSuccess(res, null, 'User deleted', 204);
115:         } catch (error) {
116:             this.handleError(error, res, 'deleteUser');
117:         }
118:     }
119: }
120: ```
121: 
122: ---
123: 
124: ## Complete Service with DI
125: 
126: ### UserService
127: 
128: ```typescript
129: // services/userService.ts
130: import { UserRepository } from '../repositories/UserRepository';
131: import { ConflictError, NotFoundError, ValidationError } from '../types/errors';
132: import type { CreateUserDTO, UpdateUserDTO, User } from '../types/user.types';
133: 
134: export class UserService {
135:     private userRepository: UserRepository;
136: 
137:     constructor(userRepository?: UserRepository) {
138:         this.userRepository = userRepository || new UserRepository();
139:     }
140: 
141:     async findById(id: string): Promise<User | null> {
142:         return await this.userRepository.findById(id);
143:     }
144: 
145:     async getAll(): Promise<User[]> {
146:         return await this.userRepository.findActive();
147:     }
148: 
149:     async create(data: CreateUserDTO): Promise<User> {
150:         // Business rule: validate age
151:         if (data.age < 18) {
152:             throw new ValidationError('User must be 18 or older');
153:         }
154: 
155:         // Business rule: check email uniqueness
156:         const existing = await this.userRepository.findByEmail(data.email);
157:         if (existing) {
158:             throw new ConflictError('Email already in use');
159:         }
160: 
161:         // Create user with profile
162:         return await this.userRepository.create({
163:             email: data.email,
164:             profile: {
165:                 create: {
166:                     firstName: data.firstName,
167:                     lastName: data.lastName,
168:                     age: data.age,
169:                 },
170:             },
171:         });
172:     }
173: 
174:     async update(id: string, data: UpdateUserDTO): Promise<User> {
175:         // Check exists
176:         const existing = await this.userRepository.findById(id);
177:         if (!existing) {
178:             throw new NotFoundError('User not found');
179:         }
180: 
181:         // Business rule: email uniqueness if changing
182:         if (data.email && data.email !== existing.email) {
183:             const emailTaken = await this.userRepository.findByEmail(data.email);
184:             if (emailTaken) {
185:                 throw new ConflictError('Email already in use');
186:             }
187:         }
188: 
189:         return await this.userRepository.update(id, data);
190:     }
191: 
192:     async delete(id: string): Promise<void> {
193:         const existing = await this.userRepository.findById(id);
194:         if (!existing) {
195:             throw new NotFoundError('User not found');
196:         }
197: 
198:         await this.userRepository.delete(id);
199:     }
200: }
201: ```
202: 
203: ---
204: 
205: ## Complete Route File
206: 
207: ### userRoutes.ts
208: 
209: ```typescript
210: // routes/userRoutes.ts
211: import { Router } from 'express';
212: import { UserController } from '../controllers/UserController';
213: import { SSOMiddlewareClient } from '../middleware/SSOMiddleware';
214: import { auditMiddleware } from '../middleware/auditMiddleware';
215: 
216: const router = Router();
217: const controller = new UserController();
218: 
219: // GET /users - List all users
220: router.get('/',
221:     SSOMiddlewareClient.verifyLoginStatus,
222:     auditMiddleware,
223:     async (req, res) => controller.listUsers(req, res)
224: );
225: 
226: // GET /users/:id - Get single user
227: router.get('/:id',
228:     SSOMiddlewareClient.verifyLoginStatus,
229:     auditMiddleware,
230:     async (req, res) => controller.getUser(req, res)
231: );
232: 
233: // POST /users - Create user
234: router.post('/',
235:     SSOMiddlewareClient.verifyLoginStatus,
236:     auditMiddleware,
237:     async (req, res) => controller.createUser(req, res)
238: );
239: 
240: // PUT /users/:id - Update user
241: router.put('/:id',
242:     SSOMiddlewareClient.verifyLoginStatus,
243:     auditMiddleware,
244:     async (req, res) => controller.updateUser(req, res)
245: );
246: 
247: // DELETE /users/:id - Delete user
248: router.delete('/:id',
249:     SSOMiddlewareClient.verifyLoginStatus,
250:     auditMiddleware,
251:     async (req, res) => controller.deleteUser(req, res)
252: );
253: 
254: export default router;
255: ```
256: 
257: ---
258: 
259: ## Complete Repository
260: 
261: ### UserRepository
262: 
263: ```typescript
264: // repositories/UserRepository.ts
265: import { PrismaService } from '@project-lifecycle-portal/database';
266: import type { User, Prisma } from '@prisma/client';
267: 
268: export class UserRepository {
269:     async findById(id: string): Promise<User | null> {
270:         return PrismaService.main.user.findUnique({
271:             where: { id },
272:             include: { profile: true },
273:         });
274:     }
275: 
276:     async findByEmail(email: string): Promise<User | null> {
277:         return PrismaService.main.user.findUnique({
278:             where: { email },
279:             include: { profile: true },
280:         });
281:     }
282: 
283:     async findActive(): Promise<User[]> {
284:         return PrismaService.main.user.findMany({
285:             where: { isActive: true },
286:             include: { profile: true },
287:             orderBy: { createdAt: 'desc' },
288:         });
289:     }
290: 
291:     async create(data: Prisma.UserCreateInput): Promise<User> {
292:         return PrismaService.main.user.create({
293:             data,
294:             include: { profile: true },
295:         });
296:     }
297: 
298:     async update(id: string, data: Prisma.UserUpdateInput): Promise<User> {
299:         return PrismaService.main.user.update({
300:             where: { id },
301:             data,
302:             include: { profile: true },
303:         });
304:     }
305: 
306:     async delete(id: string): Promise<User> {
307:         // Soft delete
308:         return PrismaService.main.user.update({
309:             where: { id },
310:             data: {
311:                 isActive: false,
312:                 deletedAt: new Date(),
313:             },
314:         });
315:     }
316: }
317: ```
318: 
319: ---
320: 
321: ## Refactoring Example: Bad to Good
322: 
323: ### BEFORE: Business Logic in Routes ❌
324: 
325: ```typescript
326: // routes/postRoutes.ts (BAD - 200+ lines)
327: router.post('/posts', async (req, res) => {
328:     try {
329:         const username = res.locals.claims.preferred_username;
330:         const responses = req.body.responses;
331:         const stepInstanceId = req.body.stepInstanceId;
332: 
333:         // ❌ Permission check in route
334:         const userId = await userProfileService.getProfileByEmail(username).then(p => p.id);
335:         const canComplete = await permissionService.canCompleteStep(userId, stepInstanceId);
336:         if (!canComplete) {
337:             return res.status(403).json({ error: 'No permission' });
338:         }
339: 
340:         // ❌ Business logic in route
341:         const post = await postRepository.create({
342:             title: req.body.title,
343:             content: req.body.content,
344:             authorId: userId
345:         });
346: 
347:         // ❌ More business logic...
348:         if (res.locals.isImpersonating) {
349:             impersonationContextStore.storeContext(...);
350:         }
351: 
352:         // ... 100+ more lines
353: 
354:         res.json({ success: true, data: result });
355:     } catch (e) {
356:         handler.handleException(res, e);
357:     }
358: });
359: ```
360: 
361: ### AFTER: Clean Separation ✅
362: 
363: **1. Clean Route:**
364: ```typescript
365: // routes/postRoutes.ts
366: import { PostController } from '../controllers/PostController';
367: 
368: const router = Router();
369: const controller = new PostController();
370: 
371: // ✅ CLEAN: 8 lines total!
372: router.post('/',
373:     SSOMiddlewareClient.verifyLoginStatus,
374:     auditMiddleware,
375:     async (req, res) => controller.createPost(req, res)
376: );
377: 
378: export default router;
379: ```
380: 
381: **2. Controller:**
382: ```typescript
383: // controllers/PostController.ts
384: export class PostController extends BaseController {
385:     private postService: PostService;
386: 
387:     constructor() {
388:         super();
389:         this.postService = new PostService();
390:     }
391: 
392:     async createPost(req: Request, res: Response): Promise<void> {
393:         try {
394:             const validated = createPostSchema.parse({
395:                 ...req.body,
396:             });
397: 
398:             const result = await this.postService.createPost(
399:                 validated,
400:                 res.locals.userId
401:             );
402: 
403:             this.handleSuccess(res, result, 'Post created successfully');
404:         } catch (error) {
405:             this.handleError(error, res, 'createPost');
406:         }
407:     }
408: }
409: ```
410: 
411: **3. Service:**
412: ```typescript
413: // services/postService.ts
414: export class PostService {
415:     async createPost(
416:         data: CreatePostDTO,
417:         userId: string
418:     ): Promise<SubmissionResult> {
419:         // Permission check
420:         const canComplete = await permissionService.canCompleteStep(
421:             userId,
422:             data.stepInstanceId
423:         );
424: 
425:         if (!canComplete) {
426:             throw new ForbiddenError('No permission to complete step');
427:         }
428: 
429:         // Execute workflow
430:         const engine = await createWorkflowEngine();
431:         const command = new CompleteStepCommand(
432:             data.stepInstanceId,
433:             userId,
434:             data.responses
435:         );
436:         const events = await engine.executeCommand(command);
437: 
438:         // Handle impersonation
439:         if (context.isImpersonating) {
440:             await this.handleImpersonation(data.stepInstanceId, context);
441:         }
442: 
443:         return { events, success: true };
444:     }
445: 
446:     private async handleImpersonation(stepInstanceId: number, context: any) {
447:         impersonationContextStore.storeContext(stepInstanceId, {
448:             originalUserId: context.originalUserId,
449:             effectiveUserId: context.effectiveUserId,
450:         });
451:     }
452: }
453: ```
454: 
455: **Result:**
456: - Route: 8 lines (was 200+)
457: - Controller: 25 lines
458: - Service: 40 lines
459: - **Testable, maintainable, reusable!**
460: 
461: ---
462: 
463: ## End-to-End Feature Example
464: 
465: ### Complete User Management Feature
466: 
467: **1. Types:**
468: ```typescript
469: // types/user.types.ts
470: export interface User {
471:     id: string;
472:     email: string;
473:     isActive: boolean;
474:     profile?: UserProfile;
475: }
476: 
477: export interface CreateUserDTO {
478:     email: string;
479:     firstName: string;
480:     lastName: string;
481:     age: number;
482: }
483: 
484: export interface UpdateUserDTO {
485:     email?: string;
486:     firstName?: string;
487:     lastName?: string;
488: }
489: ```
490: 
491: **2. Validators:**
492: ```typescript
493: // validators/userSchemas.ts
494: import { z } from 'zod';
495: 
496: export const createUserSchema = z.object({
497:     email: z.string().email(),
498:     firstName: z.string().min(1).max(100),
499:     lastName: z.string().min(1).max(100),
500:     age: z.number().int().min(18).max(120),
501: });
502: 
503: export const updateUserSchema = z.object({
504:     email: z.string().email().optional(),
505:     firstName: z.string().min(1).max(100).optional(),
506:     lastName: z.string().min(1).max(100).optional(),
507: });
508: ```
509: 
510: **3. Repository:**
511: ```typescript
512: // repositories/UserRepository.ts
513: export class UserRepository {
514:     async findById(id: string): Promise<User | null> {
515:         return PrismaService.main.user.findUnique({
516:             where: { id },
517:             include: { profile: true },
518:         });
519:     }
520: 
521:     async create(data: Prisma.UserCreateInput): Promise<User> {
522:         return PrismaService.main.user.create({
523:             data,
524:             include: { profile: true },
525:         });
526:     }
527: }
528: ```
529: 
530: **4. Service:**
531: ```typescript
532: // services/userService.ts
533: export class UserService {
534:     private userRepository: UserRepository;
535: 
536:     constructor() {
537:         this.userRepository = new UserRepository();
538:     }
539: 
540:     async create(data: CreateUserDTO): Promise<User> {
541:         const existing = await this.userRepository.findByEmail(data.email);
542:         if (existing) {
543:             throw new ConflictError('Email already exists');
544:         }
545: 
546:         return await this.userRepository.create({
547:             email: data.email,
548:             profile: {
549:                 create: {
550:                     firstName: data.firstName,
551:                     lastName: data.lastName,
552:                     age: data.age,
553:                 },
554:             },
555:         });
556:     }
557: }
558: ```
559: 
560: **5. Controller:**
561: ```typescript
562: // controllers/UserController.ts
563: export class UserController extends BaseController {
564:     private userService: UserService;
565: 
566:     constructor() {
567:         super();
568:         this.userService = new UserService();
569:     }
570: 
571:     async createUser(req: Request, res: Response): Promise<void> {
572:         try {
573:             const validated = createUserSchema.parse(req.body);
574:             const user = await this.userService.create(validated);
575:             this.handleSuccess(res, user, 'User created', 201);
576:         } catch (error) {
577:             this.handleError(error, res, 'createUser');
578:         }
579:     }
580: }
581: ```
582: 
583: **6. Routes:**
584: ```typescript
585: // routes/userRoutes.ts
586: const router = Router();
587: const controller = new UserController();
588: 
589: router.post('/',
590:     SSOMiddlewareClient.verifyLoginStatus,
591:     async (req, res) => controller.createUser(req, res)
592: );
593: 
594: export default router;
595: ```
596: 
597: **7. Register in app.ts:**
598: ```typescript
599: // app.ts
600: import userRoutes from './routes/userRoutes';
601: 
602: app.use('/api/users', userRoutes);
603: ```
604: 
605: **Complete Request Flow:**
606: ```
607: POST /api/users
608:   ↓
609: userRoutes matches /
610:   ↓
611: SSOMiddleware authenticates
612:   ↓
613: controller.createUser called
614:   ↓
615: Validates with Zod
616:   ↓
617: userService.create called
618:   ↓
619: Checks business rules
620:   ↓
621: userRepository.create called
622:   ↓
623: Prisma creates user
624:   ↓
625: Returns up the chain
626:   ↓
627: Controller formats response
628:   ↓
629: 200/201 sent to client
630: ```
631: 
632: ---
633: 
634: **Related Files:**
635: - SKILL.md
636: - [routing-and-controllers.md](routing-and-controllers.md)
637: - [services-and-repositories.md](services-and-repositories.md)
638: - [validation-patterns.md](validation-patterns.md)
````

## File: typescript/references/component-patterns.md
````markdown
  1: # Component Patterns
  2: 
  3: Modern React component architecture for the application emphasizing type safety, lazy loading, and Suspense boundaries.
  4: 
  5: ---
  6: 
  7: ## React.FC Pattern (PREFERRED)
  8: 
  9: ### Why React.FC
 10: 
 11: All components use the `React.FC<Props>` pattern for:
 12: - Explicit type safety for props
 13: - Consistent component signatures
 14: - Clear prop interface documentation
 15: - Better IDE autocomplete
 16: 
 17: ### Basic Pattern
 18: 
 19: ```typescript
 20: import React from 'react';
 21: 
 22: interface MyComponentProps {
 23:     /** User ID to display */
 24:     userId: number;
 25:     /** Optional callback when action occurs */
 26:     onAction?: () => void;
 27: }
 28: 
 29: export const MyComponent: React.FC<MyComponentProps> = ({ userId, onAction }) => {
 30:     return (
 31:         <div>
 32:             User: {userId}
 33:         </div>
 34:     );
 35: };
 36: 
 37: export default MyComponent;
 38: ```
 39: 
 40: **Key Points:**
 41: - Props interface defined separately with JSDoc comments
 42: - `React.FC<Props>` provides type safety
 43: - Destructure props in parameters
 44: - Default export at bottom
 45: 
 46: ---
 47: 
 48: ## Lazy Loading Pattern
 49: 
 50: ### When to Lazy Load
 51: 
 52: Lazy load components that are:
 53: - Heavy (DataGrid, charts, rich text editors)
 54: - Route-level components
 55: - Modal/dialog content (not shown initially)
 56: - Below-the-fold content
 57: 
 58: ### How to Lazy Load
 59: 
 60: ```typescript
 61: import React from 'react';
 62: 
 63: // Lazy load heavy component
 64: const PostDataGrid = React.lazy(() =>
 65:     import('./grids/PostDataGrid')
 66: );
 67: 
 68: // For named exports
 69: const MyComponent = React.lazy(() =>
 70:     import('./MyComponent').then(module => ({
 71:         default: module.MyComponent
 72:     }))
 73: );
 74: ```
 75: 
 76: **Example from PostTable.tsx:**
 77: 
 78: ```typescript
 79: /**
 80:  * Main post table container component
 81:  */
 82: import React, { useState, useCallback } from 'react';
 83: import { Box, Paper } from '@mui/material';
 84: 
 85: // Lazy load PostDataGrid to optimize bundle size
 86: const PostDataGrid = React.lazy(() => import('./grids/PostDataGrid'));
 87: 
 88: import { SuspenseLoader } from '~components/SuspenseLoader';
 89: 
 90: export const PostTable: React.FC<PostTableProps> = ({ formId }) => {
 91:     return (
 92:         <Box>
 93:             <SuspenseLoader>
 94:                 <PostDataGrid formId={formId} />
 95:             </SuspenseLoader>
 96:         </Box>
 97:     );
 98: };
 99: 
100: export default PostTable;
101: ```
102: 
103: ---
104: 
105: ## Suspense Boundaries
106: 
107: ### SuspenseLoader Component
108: 
109: **Import:**
110: ```typescript
111: import { SuspenseLoader } from '~components/SuspenseLoader';
112: // Or
113: import { SuspenseLoader } from '@/components/SuspenseLoader';
114: ```
115: 
116: **Usage:**
117: ```typescript
118: <SuspenseLoader>
119:     <LazyLoadedComponent />
120: </SuspenseLoader>
121: ```
122: 
123: **What it does:**
124: - Shows loading indicator while lazy component loads
125: - Smooth fade-in animation
126: - Consistent loading experience
127: - Prevents layout shift
128: 
129: ### Where to Place Suspense Boundaries
130: 
131: **Route Level:**
132: ```typescript
133: // routes/my-route/index.tsx
134: const MyPage = lazy(() => import('@/features/my-feature/components/MyPage'));
135: 
136: function Route() {
137:     return (
138:         <SuspenseLoader>
139:             <MyPage />
140:         </SuspenseLoader>
141:     );
142: }
143: ```
144: 
145: **Component Level:**
146: ```typescript
147: function ParentComponent() {
148:     return (
149:         <Box>
150:             <Header />
151:             <SuspenseLoader>
152:                 <HeavyDataGrid />
153:             </SuspenseLoader>
154:         </Box>
155:     );
156: }
157: ```
158: 
159: **Multiple Boundaries:**
160: ```typescript
161: function Page() {
162:     return (
163:         <Box>
164:             <SuspenseLoader>
165:                 <HeaderSection />
166:             </SuspenseLoader>
167: 
168:             <SuspenseLoader>
169:                 <MainContent />
170:             </SuspenseLoader>
171: 
172:             <SuspenseLoader>
173:                 <Sidebar />
174:             </SuspenseLoader>
175:         </Box>
176:     );
177: }
178: ```
179: 
180: Each section loads independently, better UX.
181: 
182: ---
183: 
184: ## Component Structure Template
185: 
186: ### Recommended Order
187: 
188: ```typescript
189: /**
190:  * Component description
191:  * What it does, when to use it
192:  */
193: import React, { useState, useCallback, useMemo, useEffect } from 'react';
194: import { Box, Paper, Button } from '@mui/material';
195: import type { SxProps, Theme } from '@mui/material';
196: import { useSuspenseQuery } from '@tanstack/react-query';
197: 
198: // Feature imports
199: import { myFeatureApi } from '../api/myFeatureApi';
200: import type { MyData } from '~types/myData';
201: 
202: // Component imports
203: import { SuspenseLoader } from '~components/SuspenseLoader';
204: 
205: // Hooks
206: import { useAuth } from '@/hooks/useAuth';
207: import { useMuiSnackbar } from '@/hooks/useMuiSnackbar';
208: 
209: // 1. PROPS INTERFACE (with JSDoc)
210: interface MyComponentProps {
211:     /** The ID of the entity to display */
212:     entityId: number;
213:     /** Optional callback when action completes */
214:     onComplete?: () => void;
215:     /** Display mode */
216:     mode?: 'view' | 'edit';
217: }
218: 
219: // 2. STYLES (if inline and <100 lines)
220: const componentStyles: Record<string, SxProps<Theme>> = {
221:     container: {
222:         p: 2,
223:         display: 'flex',
224:         flexDirection: 'column',
225:     },
226:     header: {
227:         mb: 2,
228:         display: 'flex',
229:         justifyContent: 'space-between',
230:     },
231: };
232: 
233: // 3. COMPONENT DEFINITION
234: export const MyComponent: React.FC<MyComponentProps> = ({
235:     entityId,
236:     onComplete,
237:     mode = 'view',
238: }) => {
239:     // 4. HOOKS (in this order)
240:     // - Context hooks first
241:     const { user } = useAuth();
242:     const { showSuccess, showError } = useMuiSnackbar();
243: 
244:     // - Data fetching
245:     const { data } = useSuspenseQuery({
246:         queryKey: ['myEntity', entityId],
247:         queryFn: () => myFeatureApi.getEntity(entityId),
248:     });
249: 
250:     // - Local state
251:     const [selectedItem, setSelectedItem] = useState<string | null>(null);
252:     const [isEditing, setIsEditing] = useState(mode === 'edit');
253: 
254:     // - Memoized values
255:     const filteredData = useMemo(() => {
256:         return data.filter(item => item.active);
257:     }, [data]);
258: 
259:     // - Effects
260:     useEffect(() => {
261:         // Setup
262:         return () => {
263:             // Cleanup
264:         };
265:     }, []);
266: 
267:     // 5. EVENT HANDLERS (with useCallback)
268:     const handleItemSelect = useCallback((itemId: string) => {
269:         setSelectedItem(itemId);
270:     }, []);
271: 
272:     const handleSave = useCallback(async () => {
273:         try {
274:             await myFeatureApi.updateEntity(entityId, { /* data */ });
275:             showSuccess('Entity updated successfully');
276:             onComplete?.();
277:         } catch (error) {
278:             showError('Failed to update entity');
279:         }
280:     }, [entityId, onComplete, showSuccess, showError]);
281: 
282:     // 6. RENDER
283:     return (
284:         <Box sx={componentStyles.container}>
285:             <Box sx={componentStyles.header}>
286:                 <h2>My Component</h2>
287:                 <Button onClick={handleSave}>Save</Button>
288:             </Box>
289: 
290:             <Paper sx={{ p: 2 }}>
291:                 {filteredData.map(item => (
292:                     <div key={item.id}>{item.name}</div>
293:                 ))}
294:             </Paper>
295:         </Box>
296:     );
297: };
298: 
299: // 7. EXPORT (default export at bottom)
300: export default MyComponent;
301: ```
302: 
303: ---
304: 
305: ## Component Separation
306: 
307: ### When to Split Components
308: 
309: **Split into multiple components when:**
310: - Component exceeds 300 lines
311: - Multiple distinct responsibilities
312: - Reusable sections
313: - Complex nested JSX
314: 
315: **Example:**
316: 
317: ```typescript
318: // ❌ AVOID - Monolithic
319: function MassiveComponent() {
320:     // 500+ lines
321:     // Search logic
322:     // Filter logic
323:     // Grid logic
324:     // Action panel logic
325: }
326: 
327: // ✅ PREFERRED - Modular
328: function ParentContainer() {
329:     return (
330:         <Box>
331:             <SearchAndFilter onFilter={handleFilter} />
332:             <DataGrid data={filteredData} />
333:             <ActionPanel onAction={handleAction} />
334:         </Box>
335:     );
336: }
337: ```
338: 
339: ### When to Keep Together
340: 
341: **Keep in same file when:**
342: - Component < 200 lines
343: - Tightly coupled logic
344: - Not reusable elsewhere
345: - Simple presentation component
346: 
347: ---
348: 
349: ## Export Patterns
350: 
351: ### Named Const + Default Export (PREFERRED)
352: 
353: ```typescript
354: export const MyComponent: React.FC<Props> = ({ ... }) => {
355:     // Component logic
356: };
357: 
358: export default MyComponent;
359: ```
360: 
361: **Why:**
362: - Named export for testing/refactoring
363: - Default export for lazy loading convenience
364: - Both options available to consumers
365: 
366: ### Lazy Loading Named Exports
367: 
368: ```typescript
369: const MyComponent = React.lazy(() =>
370:     import('./MyComponent').then(module => ({
371:         default: module.MyComponent
372:     }))
373: );
374: ```
375: 
376: ---
377: 
378: ## Component Communication
379: 
380: ### Props Down, Events Up
381: 
382: ```typescript
383: // Parent
384: function Parent() {
385:     const [selectedId, setSelectedId] = useState<string | null>(null);
386: 
387:     return (
388:         <Child
389:             data={data}                    // Props down
390:             onSelect={setSelectedId}       // Events up
391:         />
392:     );
393: }
394: 
395: // Child
396: interface ChildProps {
397:     data: Data[];
398:     onSelect: (id: string) => void;
399: }
400: 
401: export const Child: React.FC<ChildProps> = ({ data, onSelect }) => {
402:     return (
403:         <div onClick={() => onSelect(data[0].id)}>
404:             {/* Content */}
405:         </div>
406:     );
407: };
408: ```
409: 
410: ### Avoid Prop Drilling
411: 
412: **Use context for deep nesting:**
413: ```typescript
414: // ❌ AVOID - Prop drilling 5+ levels
415: <A prop={x}>
416:   <B prop={x}>
417:     <C prop={x}>
418:       <D prop={x}>
419:         <E prop={x} />  // Finally uses it here
420:       </D>
421:     </C>
422:   </B>
423: </A>
424: 
425: // ✅ PREFERRED - Context or TanStack Query
426: const MyContext = createContext<MyData | null>(null);
427: 
428: function Provider({ children }) {
429:     const { data } = useSuspenseQuery({ ... });
430:     return <MyContext.Provider value={data}>{children}</MyContext.Provider>;
431: }
432: 
433: function DeepChild() {
434:     const data = useContext(MyContext);
435:     // Use data directly
436: }
437: ```
438: 
439: ---
440: 
441: ## Advanced Patterns
442: 
443: ### Compound Components
444: 
445: ```typescript
446: // Card.tsx
447: export const Card: React.FC<CardProps> & {
448:     Header: typeof CardHeader;
449:     Body: typeof CardBody;
450:     Footer: typeof CardFooter;
451: } = ({ children }) => {
452:     return <Paper>{children}</Paper>;
453: };
454: 
455: Card.Header = CardHeader;
456: Card.Body = CardBody;
457: Card.Footer = CardFooter;
458: 
459: // Usage
460: <Card>
461:     <Card.Header>Title</Card.Header>
462:     <Card.Body>Content</Card.Body>
463:     <Card.Footer>Actions</Card.Footer>
464: </Card>
465: ```
466: 
467: ### Render Props (Rare, but useful)
468: 
469: ```typescript
470: interface DataProviderProps {
471:     children: (data: Data) => React.ReactNode;
472: }
473: 
474: export const DataProvider: React.FC<DataProviderProps> = ({ children }) => {
475:     const { data } = useSuspenseQuery({ ... });
476:     return <>{children(data)}</>;
477: };
478: 
479: // Usage
480: <DataProvider>
481:     {(data) => <Display data={data} />}
482: </DataProvider>
483: ```
484: 
485: ---
486: 
487: ## Summary
488: 
489: **Modern Component Recipe:**
490: 1. `React.FC<Props>` with TypeScript
491: 2. Lazy load if heavy: `React.lazy(() => import())`
492: 3. Wrap in `<SuspenseLoader>` for loading
493: 4. Use `useSuspenseQuery` for data
494: 5. Import aliases (@/, ~types, ~components)
495: 6. Event handlers with `useCallback`
496: 7. Default export at bottom
497: 8. No early returns for loading states
498: 
499: **See Also:**
500: - [data-fetching.md](data-fetching.md) - useSuspenseQuery details
501: - [loading-and-error-states.md](loading-and-error-states.md) - Suspense best practices
502: - [complete-examples.md](frontend-complete-examples.md) - Full working examples
````

## File: typescript/references/data-fetching.md
````markdown
  1: # Data Fetching Patterns
  2: 
  3: Modern data fetching using TanStack Query with Suspense boundaries, cache-first strategies, and centralized API services.
  4: 
  5: ---
  6: 
  7: ## PRIMARY PATTERN: useSuspenseQuery
  8: 
  9: ### Why useSuspenseQuery?
 10: 
 11: For **all new components**, use `useSuspenseQuery` instead of regular `useQuery`:
 12: 
 13: **Benefits:**
 14: - No `isLoading` checks needed
 15: - Integrates with Suspense boundaries
 16: - Cleaner component code
 17: - Consistent loading UX
 18: - Better error handling with error boundaries
 19: 
 20: ### Basic Pattern
 21: 
 22: ```typescript
 23: import { useSuspenseQuery } from '@tanstack/react-query';
 24: import { myFeatureApi } from '../api/myFeatureApi';
 25: 
 26: export const MyComponent: React.FC<Props> = ({ id }) => {
 27:     // No isLoading - Suspense handles it!
 28:     const { data } = useSuspenseQuery({
 29:         queryKey: ['myEntity', id],
 30:         queryFn: () => myFeatureApi.getEntity(id),
 31:     });
 32: 
 33:     // data is ALWAYS defined here (not undefined | Data)
 34:     return <div>{data.name}</div>;
 35: };
 36: 
 37: // Wrap in Suspense boundary
 38: <SuspenseLoader>
 39:     <MyComponent id={123} />
 40: </SuspenseLoader>
 41: ```
 42: 
 43: ### useSuspenseQuery vs useQuery
 44: 
 45: | Feature | useSuspenseQuery | useQuery |
 46: |---------|------------------|----------|
 47: | Loading state | Handled by Suspense | Manual `isLoading` check |
 48: | Data type | Always defined | `Data \| undefined` |
 49: | Use with | Suspense boundaries | Traditional components |
 50: | Recommended for | **NEW components** | Legacy code only |
 51: | Error handling | Error boundaries | Manual error state |
 52: 
 53: **When to use regular useQuery:**
 54: - Maintaining legacy code
 55: - Very simple cases without Suspense
 56: - Polling with background updates
 57: 
 58: **For new components: Always prefer useSuspenseQuery**
 59: 
 60: ---
 61: 
 62: ## Cache-First Strategy
 63: 
 64: ### Cache-First Pattern Example
 65: 
 66: **Smart caching** reduces API calls by checking React Query cache first:
 67: 
 68: ```typescript
 69: import { useSuspenseQuery, useQueryClient } from '@tanstack/react-query';
 70: import { postApi } from '../api/postApi';
 71: 
 72: export function useSuspensePost(postId: number) {
 73:     const queryClient = useQueryClient();
 74: 
 75:     return useSuspenseQuery({
 76:         queryKey: ['post', postId],
 77:         queryFn: async () => {
 78:             // Strategy 1: Try to get from list cache first
 79:             const cachedListData = queryClient.getQueryData<{ posts: Post[] }>([
 80:                 'posts',
 81:                 'list'
 82:             ]);
 83: 
 84:             if (cachedListData?.posts) {
 85:                 const cachedPost = cachedListData.posts.find(
 86:                     (post) => post.id === postId
 87:                 );
 88: 
 89:                 if (cachedPost) {
 90:                     return cachedPost;  // Return from cache!
 91:                 }
 92:             }
 93: 
 94:             // Strategy 2: Not in cache, fetch from API
 95:             return postApi.getPost(postId);
 96:         },
 97:         staleTime: 5 * 60 * 1000,      // Consider fresh for 5 minutes
 98:         gcTime: 10 * 60 * 1000,         // Keep in cache for 10 minutes
 99:         refetchOnWindowFocus: false,    // Don't refetch on focus
100:     });
101: }
102: ```
103: 
104: **Key Points:**
105: - Check grid/list cache before API call
106: - Avoids redundant requests
107: - `staleTime`: How long data is considered fresh
108: - `gcTime`: How long unused data stays in cache
109: - `refetchOnWindowFocus: false`: User preference
110: 
111: ---
112: 
113: ## Parallel Data Fetching
114: 
115: ### useSuspenseQueries
116: 
117: When fetching multiple independent resources:
118: 
119: ```typescript
120: import { useSuspenseQueries } from '@tanstack/react-query';
121: 
122: export const MyComponent: React.FC = () => {
123:     const [userQuery, settingsQuery, preferencesQuery] = useSuspenseQueries({
124:         queries: [
125:             {
126:                 queryKey: ['user'],
127:                 queryFn: () => userApi.getCurrentUser(),
128:             },
129:             {
130:                 queryKey: ['settings'],
131:                 queryFn: () => settingsApi.getSettings(),
132:             },
133:             {
134:                 queryKey: ['preferences'],
135:                 queryFn: () => preferencesApi.getPreferences(),
136:             },
137:         ],
138:     });
139: 
140:     // All data available, Suspense handles loading
141:     const user = userQuery.data;
142:     const settings = settingsQuery.data;
143:     const preferences = preferencesQuery.data;
144: 
145:     return <Display user={user} settings={settings} prefs={preferences} />;
146: };
147: ```
148: 
149: **Benefits:**
150: - All queries in parallel
151: - Single Suspense boundary
152: - Type-safe results
153: 
154: ---
155: 
156: ## Query Keys Organization
157: 
158: ### Naming Convention
159: 
160: ```typescript
161: // Entity list
162: ['entities', blogId]
163: ['entities', blogId, 'summary']    // With view mode
164: ['entities', blogId, 'flat']
165: 
166: // Single entity
167: ['entity', blogId, entityId]
168: 
169: // Related data
170: ['entity', entityId, 'history']
171: ['entity', entityId, 'comments']
172: 
173: // User-specific
174: ['user', userId, 'profile']
175: ['user', userId, 'permissions']
176: ```
177: 
178: **Rules:**
179: - Start with entity name (plural for lists, singular for one)
180: - Include IDs for specificity
181: - Add view mode / relationship at end
182: - Consistent across app
183: 
184: ### Query Key Examples
185: 
186: ```typescript
187: // From useSuspensePost.ts
188: queryKey: ['post', blogId, postId]
189: queryKey: ['posts-v2', blogId, 'summary']
190: 
191: // Invalidation patterns
192: queryClient.invalidateQueries({ queryKey: ['post', blogId] });  // All posts for form
193: queryClient.invalidateQueries({ queryKey: ['post'] });          // All posts
194: ```
195: 
196: ---
197: 
198: ## API Service Layer Pattern
199: 
200: ### File Structure
201: 
202: Create centralized API service per feature:
203: 
204: ```
205: features/
206:   my-feature/
207:     api/
208:       myFeatureApi.ts    # Service layer
209: ```
210: 
211: ### Service Pattern (from postApi.ts)
212: 
213: ```typescript
214: /**
215:  * Centralized API service for my-feature operations
216:  * Uses apiClient for consistent error handling
217:  */
218: import apiClient from '@/lib/apiClient';
219: import type { MyEntity, UpdatePayload } from '../types';
220: 
221: export const myFeatureApi = {
222:     /**
223:      * Fetch a single entity
224:      */
225:     getEntity: async (blogId: number, entityId: number): Promise<MyEntity> => {
226:         const { data } = await apiClient.get(
227:             `/blog/entities/${blogId}/${entityId}`
228:         );
229:         return data;
230:     },
231: 
232:     /**
233:      * Fetch all entities for a form
234:      */
235:     getEntities: async (blogId: number, view: 'summary' | 'flat'): Promise<MyEntity[]> => {
236:         const { data } = await apiClient.get(
237:             `/blog/entities/${blogId}`,
238:             { params: { view } }
239:         );
240:         return data.rows;
241:     },
242: 
243:     /**
244:      * Update entity
245:      */
246:     updateEntity: async (
247:         blogId: number,
248:         entityId: number,
249:         payload: UpdatePayload
250:     ): Promise<MyEntity> => {
251:         const { data } = await apiClient.put(
252:             `/blog/entities/${blogId}/${entityId}`,
253:             payload
254:         );
255:         return data;
256:     },
257: 
258:     /**
259:      * Delete entity
260:      */
261:     deleteEntity: async (blogId: number, entityId: number): Promise<void> => {
262:         await apiClient.delete(`/blog/entities/${blogId}/${entityId}`);
263:     },
264: };
265: ```
266: 
267: **Key Points:**
268: - Export single object with methods
269: - Use `apiClient` (axios instance from `@/lib/apiClient`)
270: - Type-safe parameters and returns
271: - JSDoc comments for each method
272: - Centralized error handling (apiClient handles it)
273: 
274: ---
275: 
276: ## Route Format Rules (IMPORTANT)
277: 
278: ### Correct Format
279: 
280: ```typescript
281: // ✅ CORRECT - Direct service path
282: await apiClient.get('/blog/posts/123');
283: await apiClient.post('/projects/create', data);
284: await apiClient.put('/users/update/456', updates);
285: await apiClient.get('/email/templates');
286: 
287: // ❌ WRONG - Do NOT add /api/ prefix
288: await apiClient.get('/api/blog/posts/123');  // WRONG!
289: await apiClient.post('/api/projects/create', data); // WRONG!
290: ```
291: 
292: **Microservice Routing:**
293: - Form service: `/blog/*`
294: - Projects service: `/projects/*`
295: - Email service: `/email/*`
296: - Users service: `/users/*`
297: 
298: **Why:** API routing is handled by proxy configuration, no `/api/` prefix needed.
299: 
300: ---
301: 
302: ## Mutations
303: 
304: ### Basic Mutation Pattern
305: 
306: ```typescript
307: import { useMutation, useQueryClient } from '@tanstack/react-query';
308: import { myFeatureApi } from '../api/myFeatureApi';
309: import { useMuiSnackbar } from '@/hooks/useMuiSnackbar';
310: 
311: export const MyComponent: React.FC = () => {
312:     const queryClient = useQueryClient();
313:     const { showSuccess, showError } = useMuiSnackbar();
314: 
315:     const updateMutation = useMutation({
316:         mutationFn: (payload: UpdatePayload) =>
317:             myFeatureApi.updateEntity(blogId, entityId, payload),
318: 
319:         onSuccess: () => {
320:             // Invalidate and refetch
321:             queryClient.invalidateQueries({
322:                 queryKey: ['entity', blogId, entityId]
323:             });
324:             showSuccess('Entity updated successfully');
325:         },
326: 
327:         onError: (error) => {
328:             showError('Failed to update entity');
329:             console.error('Update error:', error);
330:         },
331:     });
332: 
333:     const handleUpdate = () => {
334:         updateMutation.mutate({ name: 'New Name' });
335:     };
336: 
337:     return (
338:         <Button
339:             onClick={handleUpdate}
340:             disabled={updateMutation.isPending}
341:         >
342:             {updateMutation.isPending ? 'Updating...' : 'Update'}
343:         </Button>
344:     );
345: };
346: ```
347: 
348: ### Optimistic Updates
349: 
350: ```typescript
351: const updateMutation = useMutation({
352:     mutationFn: (payload) => myFeatureApi.update(id, payload),
353: 
354:     // Optimistic update
355:     onMutate: async (newData) => {
356:         // Cancel outgoing refetches
357:         await queryClient.cancelQueries({ queryKey: ['entity', id] });
358: 
359:         // Snapshot current value
360:         const previousData = queryClient.getQueryData(['entity', id]);
361: 
362:         // Optimistically update
363:         queryClient.setQueryData(['entity', id], (old) => ({
364:             ...old,
365:             ...newData,
366:         }));
367: 
368:         // Return rollback function
369:         return { previousData };
370:     },
371: 
372:     // Rollback on error
373:     onError: (err, newData, context) => {
374:         queryClient.setQueryData(['entity', id], context.previousData);
375:         showError('Update failed');
376:     },
377: 
378:     // Refetch after success or error
379:     onSettled: () => {
380:         queryClient.invalidateQueries({ queryKey: ['entity', id] });
381:     },
382: });
383: ```
384: 
385: ---
386: 
387: ## Advanced Query Patterns
388: 
389: ### Prefetching
390: 
391: ```typescript
392: export function usePrefetchEntity() {
393:     const queryClient = useQueryClient();
394: 
395:     return (blogId: number, entityId: number) => {
396:         return queryClient.prefetchQuery({
397:             queryKey: ['entity', blogId, entityId],
398:             queryFn: () => myFeatureApi.getEntity(blogId, entityId),
399:             staleTime: 5 * 60 * 1000,
400:         });
401:     };
402: }
403: 
404: // Usage: Prefetch on hover
405: <div onMouseEnter={() => prefetch(blogId, id)}>
406:     <Link to={`/entity/${id}`}>View</Link>
407: </div>
408: ```
409: 
410: ### Cache Access Without Fetching
411: 
412: ```typescript
413: export function useEntityFromCache(blogId: number, entityId: number) {
414:     const queryClient = useQueryClient();
415: 
416:     // Get from cache, don't fetch if missing
417:     const directCache = queryClient.getQueryData<MyEntity>(['entity', blogId, entityId]);
418: 
419:     if (directCache) return directCache;
420: 
421:     // Try grid cache
422:     const gridCache = queryClient.getQueryData<{ rows: MyEntity[] }>(['entities-v2', blogId]);
423: 
424:     return gridCache?.rows.find(row => row.id === entityId);
425: }
426: ```
427: 
428: ### Dependent Queries
429: 
430: ```typescript
431: // Fetch user first, then user's settings
432: const { data: user } = useSuspenseQuery({
433:     queryKey: ['user', userId],
434:     queryFn: () => userApi.getUser(userId),
435: });
436: 
437: const { data: settings } = useSuspenseQuery({
438:     queryKey: ['user', userId, 'settings'],
439:     queryFn: () => settingsApi.getUserSettings(user.id),
440:     // Automatically waits for user to load due to Suspense
441: });
442: ```
443: 
444: ---
445: 
446: ## API Client Configuration
447: 
448: ### Using apiClient
449: 
450: ```typescript
451: import apiClient from '@/lib/apiClient';
452: 
453: // apiClient is a configured axios instance
454: // Automatically includes:
455: // - Base URL configuration
456: // - Cookie-based authentication
457: // - Error interceptors
458: // - Response transformers
459: ```
460: 
461: **Do NOT create new axios instances** - use apiClient for consistency.
462: 
463: ---
464: 
465: ## Error Handling in Queries
466: 
467: ### onError Callback
468: 
469: ```typescript
470: import { useMuiSnackbar } from '@/hooks/useMuiSnackbar';
471: 
472: const { showError } = useMuiSnackbar();
473: 
474: const { data } = useSuspenseQuery({
475:     queryKey: ['entity', id],
476:     queryFn: () => myFeatureApi.getEntity(id),
477: 
478:     // Handle errors
479:     onError: (error) => {
480:         showError('Failed to load entity');
481:         console.error('Load error:', error);
482:     },
483: });
484: ```
485: 
486: ### Error Boundaries
487: 
488: Combine with Error Boundaries for comprehensive error handling:
489: 
490: ```typescript
491: import { ErrorBoundary } from 'react-error-boundary';
492: 
493: <ErrorBoundary
494:     fallback={<ErrorDisplay />}
495:     onError={(error) => console.error(error)}
496: >
497:     <SuspenseLoader>
498:         <ComponentWithSuspenseQuery />
499:     </SuspenseLoader>
500: </ErrorBoundary>
501: ```
502: 
503: ---
504: 
505: ## Complete Examples
506: 
507: ### Example 1: Simple Entity Fetch
508: 
509: ```typescript
510: import React from 'react';
511: import { useSuspenseQuery } from '@tanstack/react-query';
512: import { Box, Typography } from '@mui/material';
513: import { userApi } from '../api/userApi';
514: 
515: interface UserProfileProps {
516:     userId: string;
517: }
518: 
519: export const UserProfile: React.FC<UserProfileProps> = ({ userId }) => {
520:     const { data: user } = useSuspenseQuery({
521:         queryKey: ['user', userId],
522:         queryFn: () => userApi.getUser(userId),
523:         staleTime: 5 * 60 * 1000,
524:     });
525: 
526:     return (
527:         <Box>
528:             <Typography variant='h5'>{user.name}</Typography>
529:             <Typography>{user.email}</Typography>
530:         </Box>
531:     );
532: };
533: 
534: // Usage with Suspense
535: <SuspenseLoader>
536:     <UserProfile userId='123' />
537: </SuspenseLoader>
538: ```
539: 
540: ### Example 2: Cache-First Strategy
541: 
542: ```typescript
543: import { useSuspenseQuery, useQueryClient } from '@tanstack/react-query';
544: import { postApi } from '../api/postApi';
545: import type { Post } from '../types';
546: 
547: /**
548:  * Hook with cache-first strategy
549:  * Checks grid cache before API call
550:  */
551: export function useSuspensePost(blogId: number, postId: number) {
552:     const queryClient = useQueryClient();
553: 
554:     return useSuspenseQuery<Post, Error>({
555:         queryKey: ['post', blogId, postId],
556:         queryFn: async () => {
557:             // 1. Check grid cache first
558:             const gridCache = queryClient.getQueryData<{ rows: Post[] }>([
559:                 'posts-v2',
560:                 blogId,
561:                 'summary'
562:             ]) || queryClient.getQueryData<{ rows: Post[] }>([
563:                 'posts-v2',
564:                 blogId,
565:                 'flat'
566:             ]);
567: 
568:             if (gridCache?.rows) {
569:                 const cached = gridCache.rows.find(row => row.S_ID === postId);
570:                 if (cached) {
571:                     return cached;  // Reuse grid data
572:                 }
573:             }
574: 
575:             // 2. Not in cache, fetch directly
576:             return postApi.getPost(blogId, postId);
577:         },
578:         staleTime: 5 * 60 * 1000,
579:         gcTime: 10 * 60 * 1000,
580:         refetchOnWindowFocus: false,
581:     });
582: }
583: ```
584: 
585: **Benefits:**
586: - Avoids duplicate API calls
587: - Instant data if already loaded
588: - Falls back to API if not cached
589: 
590: ### Example 3: Parallel Fetching
591: 
592: ```typescript
593: import { useSuspenseQueries } from '@tanstack/react-query';
594: 
595: export const Dashboard: React.FC = () => {
596:     const [statsQuery, projectsQuery, notificationsQuery] = useSuspenseQueries({
597:         queries: [
598:             {
599:                 queryKey: ['stats'],
600:                 queryFn: () => statsApi.getStats(),
601:             },
602:             {
603:                 queryKey: ['projects', 'active'],
604:                 queryFn: () => projectsApi.getActiveProjects(),
605:             },
606:             {
607:                 queryKey: ['notifications', 'unread'],
608:                 queryFn: () => notificationsApi.getUnread(),
609:             },
610:         ],
611:     });
612: 
613:     return (
614:         <Box>
615:             <StatsCard data={statsQuery.data} />
616:             <ProjectsList projects={projectsQuery.data} />
617:             <Notifications items={notificationsQuery.data} />
618:         </Box>
619:     );
620: };
621: ```
622: 
623: ---
624: 
625: ## Mutations with Cache Invalidation
626: 
627: ### Update Mutation
628: 
629: ```typescript
630: import { useMutation, useQueryClient } from '@tanstack/react-query';
631: import { postApi } from '../api/postApi';
632: import { useMuiSnackbar } from '@/hooks/useMuiSnackbar';
633: 
634: export const useUpdatePost = () => {
635:     const queryClient = useQueryClient();
636:     const { showSuccess, showError } = useMuiSnackbar();
637: 
638:     return useMutation({
639:         mutationFn: ({ blogId, postId, data }: UpdateParams) =>
640:             postApi.updatePost(blogId, postId, data),
641: 
642:         onSuccess: (data, variables) => {
643:             // Invalidate specific post
644:             queryClient.invalidateQueries({
645:                 queryKey: ['post', variables.blogId, variables.postId]
646:             });
647: 
648:             // Invalidate list to refresh grid
649:             queryClient.invalidateQueries({
650:                 queryKey: ['posts-v2', variables.blogId]
651:             });
652: 
653:             showSuccess('Post updated');
654:         },
655: 
656:         onError: (error) => {
657:             showError('Failed to update post');
658:             console.error('Update error:', error);
659:         },
660:     });
661: };
662: 
663: // Usage
664: const updatePost = useUpdatePost();
665: 
666: const handleSave = () => {
667:     updatePost.mutate({
668:         blogId: 123,
669:         postId: 456,
670:         data: { responses: { '101': 'value' } }
671:     });
672: };
673: ```
674: 
675: ### Delete Mutation
676: 
677: ```typescript
678: export const useDeletePost = () => {
679:     const queryClient = useQueryClient();
680:     const { showSuccess, showError } = useMuiSnackbar();
681: 
682:     return useMutation({
683:         mutationFn: ({ blogId, postId }: DeleteParams) =>
684:             postApi.deletePost(blogId, postId),
685: 
686:         onSuccess: (data, variables) => {
687:             // Remove from cache manually (optimistic)
688:             queryClient.setQueryData<{ rows: Post[] }>(
689:                 ['posts-v2', variables.blogId],
690:                 (old) => ({
691:                     ...old,
692:                     rows: old?.rows.filter(row => row.S_ID !== variables.postId) || []
693:                 })
694:             );
695: 
696:             showSuccess('Post deleted');
697:         },
698: 
699:         onError: (error, variables) => {
700:             // Rollback - refetch to get accurate state
701:             queryClient.invalidateQueries({
702:                 queryKey: ['posts-v2', variables.blogId]
703:             });
704:             showError('Failed to delete post');
705:         },
706:     });
707: };
708: ```
709: 
710: ---
711: 
712: ## Query Configuration Best Practices
713: 
714: ### Default Configuration
715: 
716: ```typescript
717: // In QueryClientProvider setup
718: const queryClient = new QueryClient({
719:     defaultOptions: {
720:         queries: {
721:             staleTime: 1000 * 60 * 5,        // 5 minutes
722:             gcTime: 1000 * 60 * 10,           // 10 minutes (was cacheTime)
723:             refetchOnWindowFocus: false,       // Don't refetch on focus
724:             refetchOnMount: false,             // Don't refetch on mount if fresh
725:             retry: 1,                          // Retry failed queries once
726:         },
727:     },
728: });
729: ```
730: 
731: ### Per-Query Overrides
732: 
733: ```typescript
734: // Frequently changing data - shorter staleTime
735: useSuspenseQuery({
736:     queryKey: ['notifications', 'unread'],
737:     queryFn: () => notificationApi.getUnread(),
738:     staleTime: 30 * 1000,  // 30 seconds
739: });
740: 
741: // Rarely changing data - longer staleTime
742: useSuspenseQuery({
743:     queryKey: ['form', blogId, 'structure'],
744:     queryFn: () => formApi.getStructure(blogId),
745:     staleTime: 30 * 60 * 1000,  // 30 minutes
746: });
747: ```
748: 
749: ---
750: 
751: ## Summary
752: 
753: **Modern Data Fetching Recipe:**
754: 
755: 1. **Create API Service**: `features/X/api/XApi.ts` using apiClient
756: 2. **Use useSuspenseQuery**: In components wrapped by SuspenseLoader
757: 3. **Cache-First**: Check grid cache before API call
758: 4. **Query Keys**: Consistent naming ['entity', id]
759: 5. **Route Format**: `/blog/route` NOT `/api/blog/route`
760: 6. **Mutations**: invalidateQueries after success
761: 7. **Error Handling**: onError + useMuiSnackbar
762: 8. **Type Safety**: Type all parameters and returns
763: 
764: **See Also:**
765: - [component-patterns.md](component-patterns.md) - Suspense integration
766: - [loading-and-error-states.md](loading-and-error-states.md) - SuspenseLoader usage
767: - [complete-examples.md](frontend-complete-examples.md) - Full working examples
````

## File: typescript/references/database-patterns.md
````markdown
  1: # Database Patterns - Prisma Best Practices
  2: 
  3: Complete guide to database access patterns using Prisma in backend microservices.
  4: 
  5: ## Table of Contents
  6: 
  7: - [PrismaService Usage](#prismaservice-usage)
  8: - [Repository Pattern](#repository-pattern)
  9: - [Transaction Patterns](#transaction-patterns)
 10: - [Query Optimization](#query-optimization)
 11: - [N+1 Query Prevention](#n1-query-prevention)
 12: - [Error Handling](#error-handling)
 13: 
 14: ---
 15: 
 16: ## PrismaService Usage
 17: 
 18: ### Basic Pattern
 19: 
 20: ```typescript
 21: import { PrismaService } from '@project-lifecycle-portal/database';
 22: 
 23: // Always use PrismaService.main
 24: const users = await PrismaService.main.user.findMany();
 25: ```
 26: 
 27: ### Check Availability
 28: 
 29: ```typescript
 30: if (!PrismaService.isAvailable) {
 31:     throw new Error('Prisma client not initialized');
 32: }
 33: 
 34: const user = await PrismaService.main.user.findUnique({ where: { id } });
 35: ```
 36: 
 37: ---
 38: 
 39: ## Repository Pattern
 40: 
 41: ### Why Use Repositories
 42: 
 43: ✅ **Use repositories when:**
 44: - Complex queries with joins/includes
 45: - Query used in multiple places
 46: - Need caching layer
 47: - Want to mock for testing
 48: 
 49: ❌ **Skip repositories for:**
 50: - Simple one-off queries
 51: - Prototyping (can refactor later)
 52: 
 53: ### Repository Template
 54: 
 55: ```typescript
 56: export class UserRepository {
 57:     async findById(id: string): Promise<User | null> {
 58:         return PrismaService.main.user.findUnique({
 59:             where: { id },
 60:             include: { profile: true },
 61:         });
 62:     }
 63: 
 64:     async findActive(): Promise<User[]> {
 65:         return PrismaService.main.user.findMany({
 66:             where: { isActive: true },
 67:             orderBy: { createdAt: 'desc' },
 68:         });
 69:     }
 70: 
 71:     async create(data: Prisma.UserCreateInput): Promise<User> {
 72:         return PrismaService.main.user.create({ data });
 73:     }
 74: }
 75: ```
 76: 
 77: ---
 78: 
 79: ## Transaction Patterns
 80: 
 81: ### Simple Transaction
 82: 
 83: ```typescript
 84: const result = await PrismaService.main.$transaction(async (tx) => {
 85:     const user = await tx.user.create({ data: userData });
 86:     const profile = await tx.userProfile.create({ data: { userId: user.id } });
 87:     return { user, profile };
 88: });
 89: ```
 90: 
 91: ### Interactive Transaction
 92: 
 93: ```typescript
 94: const result = await PrismaService.main.$transaction(
 95:     async (tx) => {
 96:         const user = await tx.user.findUnique({ where: { id } });
 97:         if (!user) throw new Error('User not found');
 98: 
 99:         return await tx.user.update({
100:             where: { id },
101:             data: { lastLogin: new Date() },
102:         });
103:     },
104:     {
105:         maxWait: 5000,
106:         timeout: 10000,
107:     }
108: );
109: ```
110: 
111: ---
112: 
113: ## Query Optimization
114: 
115: ### Use select to Limit Fields
116: 
117: ```typescript
118: // ❌ Fetches all fields
119: const users = await PrismaService.main.user.findMany();
120: 
121: // ✅ Only fetch needed fields
122: const users = await PrismaService.main.user.findMany({
123:     select: {
124:         id: true,
125:         email: true,
126:         profile: { select: { firstName: true, lastName: true } },
127:     },
128: });
129: ```
130: 
131: ### Use include Carefully
132: 
133: ```typescript
134: // ❌ Excessive includes
135: const user = await PrismaService.main.user.findUnique({
136:     where: { id },
137:     include: {
138:         profile: true,
139:         posts: { include: { comments: true } },
140:         workflows: { include: { steps: { include: { actions: true } } } },
141:     },
142: });
143: 
144: // ✅ Only include what you need
145: const user = await PrismaService.main.user.findUnique({
146:     where: { id },
147:     include: { profile: true },
148: });
149: ```
150: 
151: ---
152: 
153: ## N+1 Query Prevention
154: 
155: ### Problem: N+1 Queries
156: 
157: ```typescript
158: // ❌ N+1 Query Problem
159: const users = await PrismaService.main.user.findMany(); // 1 query
160: 
161: for (const user of users) {
162:     // N queries (one per user)
163:     const profile = await PrismaService.main.userProfile.findUnique({
164:         where: { userId: user.id },
165:     });
166: }
167: ```
168: 
169: ### Solution: Use include or Batching
170: 
171: ```typescript
172: // ✅ Single query with include
173: const users = await PrismaService.main.user.findMany({
174:     include: { profile: true },
175: });
176: 
177: // ✅ Or batch query
178: const userIds = users.map(u => u.id);
179: const profiles = await PrismaService.main.userProfile.findMany({
180:     where: { userId: { in: userIds } },
181: });
182: ```
183: 
184: ---
185: 
186: ## Error Handling
187: 
188: ### Prisma Error Types
189: 
190: ```typescript
191: import { Prisma } from '@prisma/client';
192: 
193: try {
194:     await PrismaService.main.user.create({ data });
195: } catch (error) {
196:     if (error instanceof Prisma.PrismaClientKnownRequestError) {
197:         // Unique constraint violation
198:         if (error.code === 'P2002') {
199:             throw new ConflictError('Email already exists');
200:         }
201: 
202:         // Foreign key constraint
203:         if (error.code === 'P2003') {
204:             throw new ValidationError('Invalid reference');
205:         }
206: 
207:         // Record not found
208:         if (error.code === 'P2025') {
209:             throw new NotFoundError('Record not found');
210:         }
211:     }
212: 
213:     // Unknown error
214:     Sentry.captureException(error);
215:     throw error;
216: }
217: ```
218: 
219: ---
220: 
221: **Related Files:**
222: - SKILL.md
223: - [services-and-repositories.md](services-and-repositories.md)
224: - [async-and-errors.md](async-and-errors.md)
````

## File: typescript/references/frontend-complete-examples.md
````markdown
  1: # Complete Examples
  2: 
  3: Full working examples combining all modern patterns: React.FC, lazy loading, Suspense, useSuspenseQuery, styling, routing, and error handling.
  4: 
  5: ---
  6: 
  7: ## Example 1: Complete Modern Component
  8: 
  9: Combines: React.FC, useSuspenseQuery, cache-first, useCallback, styling, error handling
 10: 
 11: ```typescript
 12: /**
 13:  * User profile display component
 14:  * Demonstrates modern patterns with Suspense and TanStack Query
 15:  */
 16: import React, { useState, useCallback, useMemo } from 'react';
 17: import { Box, Paper, Typography, Button, Avatar } from '@mui/material';
 18: import type { SxProps, Theme } from '@mui/material';
 19: import { useSuspenseQuery, useMutation, useQueryClient } from '@tanstack/react-query';
 20: import { userApi } from '../api/userApi';
 21: import { useMuiSnackbar } from '@/hooks/useMuiSnackbar';
 22: import type { User } from '~types/user';
 23: 
 24: // Styles object
 25: const componentStyles: Record<string, SxProps<Theme>> = {
 26:     container: {
 27:         p: 3,
 28:         maxWidth: 600,
 29:         margin: '0 auto',
 30:     },
 31:     header: {
 32:         display: 'flex',
 33:         alignItems: 'center',
 34:         gap: 2,
 35:         mb: 3,
 36:     },
 37:     content: {
 38:         display: 'flex',
 39:         flexDirection: 'column',
 40:         gap: 2,
 41:     },
 42:     actions: {
 43:         display: 'flex',
 44:         gap: 1,
 45:         mt: 2,
 46:     },
 47: };
 48: 
 49: interface UserProfileProps {
 50:     userId: string;
 51:     onUpdate?: () => void;
 52: }
 53: 
 54: export const UserProfile: React.FC<UserProfileProps> = ({ userId, onUpdate }) => {
 55:     const queryClient = useQueryClient();
 56:     const { showSuccess, showError } = useMuiSnackbar();
 57:     const [isEditing, setIsEditing] = useState(false);
 58: 
 59:     // Suspense query - no isLoading needed!
 60:     const { data: user } = useSuspenseQuery({
 61:         queryKey: ['user', userId],
 62:         queryFn: () => userApi.getUser(userId),
 63:         staleTime: 5 * 60 * 1000,
 64:     });
 65: 
 66:     // Update mutation
 67:     const updateMutation = useMutation({
 68:         mutationFn: (updates: Partial<User>) =>
 69:             userApi.updateUser(userId, updates),
 70: 
 71:         onSuccess: () => {
 72:             queryClient.invalidateQueries({ queryKey: ['user', userId] });
 73:             showSuccess('Profile updated');
 74:             setIsEditing(false);
 75:             onUpdate?.();
 76:         },
 77: 
 78:         onError: () => {
 79:             showError('Failed to update profile');
 80:         },
 81:     });
 82: 
 83:     // Memoized computed value
 84:     const fullName = useMemo(() => {
 85:         return `${user.firstName} ${user.lastName}`;
 86:     }, [user.firstName, user.lastName]);
 87: 
 88:     // Event handlers with useCallback
 89:     const handleEdit = useCallback(() => {
 90:         setIsEditing(true);
 91:     }, []);
 92: 
 93:     const handleSave = useCallback(() => {
 94:         updateMutation.mutate({
 95:             firstName: user.firstName,
 96:             lastName: user.lastName,
 97:         });
 98:     }, [user, updateMutation]);
 99: 
100:     const handleCancel = useCallback(() => {
101:         setIsEditing(false);
102:     }, []);
103: 
104:     return (
105:         <Paper sx={componentStyles.container}>
106:             <Box sx={componentStyles.header}>
107:                 <Avatar sx={{ width: 64, height: 64 }}>
108:                     {user.firstName[0]}{user.lastName[0]}
109:                 </Avatar>
110:                 <Box>
111:                     <Typography variant='h5'>{fullName}</Typography>
112:                     <Typography color='text.secondary'>{user.email}</Typography>
113:                 </Box>
114:             </Box>
115: 
116:             <Box sx={componentStyles.content}>
117:                 <Typography>Username: {user.username}</Typography>
118:                 <Typography>Roles: {user.roles.join(', ')}</Typography>
119:             </Box>
120: 
121:             <Box sx={componentStyles.actions}>
122:                 {!isEditing ? (
123:                     <Button variant='contained' onClick={handleEdit}>
124:                         Edit Profile
125:                     </Button>
126:                 ) : (
127:                     <>
128:                         <Button
129:                             variant='contained'
130:                             onClick={handleSave}
131:                             disabled={updateMutation.isPending}
132:                         >
133:                             {updateMutation.isPending ? 'Saving...' : 'Save'}
134:                         </Button>
135:                         <Button onClick={handleCancel}>
136:                             Cancel
137:                         </Button>
138:                     </>
139:                 )}
140:             </Box>
141:         </Paper>
142:     );
143: };
144: 
145: export default UserProfile;
146: ```
147: 
148: **Usage:**
149: ```typescript
150: <SuspenseLoader>
151:     <UserProfile userId='123' onUpdate={() => console.log('Updated')} />
152: </SuspenseLoader>
153: ```
154: 
155: ---
156: 
157: ## Example 2: Complete Feature Structure
158: 
159: Real example based on `features/posts/`:
160: 
161: ```
162: features/
163:   users/
164:     api/
165:       userApi.ts                # API service layer
166:     components/
167:       UserProfile.tsx           # Main component (from Example 1)
168:       UserList.tsx              # List component
169:       UserBlog.tsx              # Blog component
170:       modals/
171:         DeleteUserModal.tsx     # Modal component
172:     hooks/
173:       useSuspenseUser.ts        # Suspense query hook
174:       useUserMutations.ts       # Mutation hooks
175:       useUserPermissions.ts     # Feature-specific hook
176:     helpers/
177:       userHelpers.ts            # Utility functions
178:       validation.ts             # Validation logic
179:     types/
180:       index.ts                  # TypeScript interfaces
181:     index.ts                    # Public API exports
182: ```
183: 
184: ### API Service (userApi.ts)
185: 
186: ```typescript
187: import apiClient from '@/lib/apiClient';
188: import type { User, CreateUserPayload, UpdateUserPayload } from '../types';
189: 
190: export const userApi = {
191:     getUser: async (userId: string): Promise<User> => {
192:         const { data } = await apiClient.get(`/users/${userId}`);
193:         return data;
194:     },
195: 
196:     getUsers: async (): Promise<User[]> => {
197:         const { data } = await apiClient.get('/users');
198:         return data;
199:     },
200: 
201:     createUser: async (payload: CreateUserPayload): Promise<User> => {
202:         const { data } = await apiClient.post('/users', payload);
203:         return data;
204:     },
205: 
206:     updateUser: async (userId: string, payload: UpdateUserPayload): Promise<User> => {
207:         const { data } = await apiClient.put(`/users/${userId}`, payload);
208:         return data;
209:     },
210: 
211:     deleteUser: async (userId: string): Promise<void> => {
212:         await apiClient.delete(`/users/${userId}`);
213:     },
214: };
215: ```
216: 
217: ### Suspense Hook (useSuspenseUser.ts)
218: 
219: ```typescript
220: import { useSuspenseQuery } from '@tanstack/react-query';
221: import { userApi } from '../api/userApi';
222: import type { User } from '../types';
223: 
224: export function useSuspenseUser(userId: string) {
225:     return useSuspenseQuery<User, Error>({
226:         queryKey: ['user', userId],
227:         queryFn: () => userApi.getUser(userId),
228:         staleTime: 5 * 60 * 1000,
229:         gcTime: 10 * 60 * 1000,
230:     });
231: }
232: 
233: export function useSuspenseUsers() {
234:     return useSuspenseQuery<User[], Error>({
235:         queryKey: ['users'],
236:         queryFn: () => userApi.getUsers(),
237:         staleTime: 1 * 60 * 1000,  // Shorter for list
238:     });
239: }
240: ```
241: 
242: ### Types (types/index.ts)
243: 
244: ```typescript
245: export interface User {
246:     id: string;
247:     username: string;
248:     email: string;
249:     firstName: string;
250:     lastName: string;
251:     roles: string[];
252:     createdAt: string;
253:     updatedAt: string;
254: }
255: 
256: export interface CreateUserPayload {
257:     username: string;
258:     email: string;
259:     firstName: string;
260:     lastName: string;
261:     password: string;
262: }
263: 
264: export type UpdateUserPayload = Partial<Omit<User, 'id' | 'createdAt' | 'updatedAt'>>;
265: ```
266: 
267: ### Public Exports (index.ts)
268: 
269: ```typescript
270: // Export components
271: export { UserProfile } from './components/UserProfile';
272: export { UserList } from './components/UserList';
273: 
274: // Export hooks
275: export { useSuspenseUser, useSuspenseUsers } from './hooks/useSuspenseUser';
276: export { useUserMutations } from './hooks/useUserMutations';
277: 
278: // Export API
279: export { userApi } from './api/userApi';
280: 
281: // Export types
282: export type { User, CreateUserPayload, UpdateUserPayload } from './types';
283: ```
284: 
285: ---
286: 
287: ## Example 3: Complete Route with Lazy Loading
288: 
289: ```typescript
290: /**
291:  * User profile route
292:  * Path: /users/:userId
293:  */
294: 
295: import { createFileRoute } from '@tanstack/react-router';
296: import { lazy } from 'react';
297: import { SuspenseLoader } from '~components/SuspenseLoader';
298: 
299: // Lazy load the UserProfile component
300: const UserProfile = lazy(() =>
301:     import('@/features/users/components/UserProfile').then(
302:         (module) => ({ default: module.UserProfile })
303:     )
304: );
305: 
306: export const Route = createFileRoute('/users/$userId')({
307:     component: UserProfilePage,
308:     loader: ({ params }) => ({
309:         crumb: `User ${params.userId}`,
310:     }),
311: });
312: 
313: function UserProfilePage() {
314:     const { userId } = Route.useParams();
315: 
316:     return (
317:         <SuspenseLoader>
318:             <UserProfile
319:                 userId={userId}
320:                 onUpdate={() => console.log('Profile updated')}
321:             />
322:         </SuspenseLoader>
323:     );
324: }
325: 
326: export default UserProfilePage;
327: ```
328: 
329: ---
330: 
331: ## Example 4: List with Search and Filtering
332: 
333: ```typescript
334: import React, { useState, useMemo } from 'react';
335: import { Box, TextField, List, ListItem } from '@mui/material';
336: import { useDebounce } from 'use-debounce';
337: import { useSuspenseQuery } from '@tanstack/react-query';
338: import { userApi } from '../api/userApi';
339: 
340: export const UserList: React.FC = () => {
341:     const [searchTerm, setSearchTerm] = useState('');
342:     const [debouncedSearch] = useDebounce(searchTerm, 300);
343: 
344:     const { data: users } = useSuspenseQuery({
345:         queryKey: ['users'],
346:         queryFn: () => userApi.getUsers(),
347:     });
348: 
349:     // Memoized filtering
350:     const filteredUsers = useMemo(() => {
351:         if (!debouncedSearch) return users;
352: 
353:         return users.filter(user =>
354:             user.name.toLowerCase().includes(debouncedSearch.toLowerCase()) ||
355:             user.email.toLowerCase().includes(debouncedSearch.toLowerCase())
356:         );
357:     }, [users, debouncedSearch]);
358: 
359:     return (
360:         <Box>
361:             <TextField
362:                 value={searchTerm}
363:                 onChange={(e) => setSearchTerm(e.target.value)}
364:                 placeholder='Search users...'
365:                 fullWidth
366:                 sx={{ mb: 2 }}
367:             />
368: 
369:             <List>
370:                 {filteredUsers.map(user => (
371:                     <ListItem key={user.id}>
372:                         {user.name} - {user.email}
373:                     </ListItem>
374:                 ))}
375:             </List>
376:         </Box>
377:     );
378: };
379: ```
380: 
381: ---
382: 
383: ## Example 5: Blog with Validation
384: 
385: ```typescript
386: import React from 'react';
387: import { Box, TextField, Button, Paper } from '@mui/material';
388: import { useBlog } from 'react-hook-blog';
389: import { zodResolver } from '@hookblog/resolvers/zod';
390: import { z } from 'zod';
391: import { useMutation, useQueryClient } from '@tanstack/react-query';
392: import { userApi } from '../api/userApi';
393: import { useMuiSnackbar } from '@/hooks/useMuiSnackbar';
394: 
395: const userSchema = z.object({
396:     username: z.string().min(3).max(50),
397:     email: z.string().email(),
398:     firstName: z.string().min(1),
399:     lastName: z.string().min(1),
400: });
401: 
402: type UserBlogData = z.infer<typeof userSchema>;
403: 
404: interface CreateUserBlogProps {
405:     onSuccess?: () => void;
406: }
407: 
408: export const CreateUserBlog: React.FC<CreateUserBlogProps> = ({ onSuccess }) => {
409:     const queryClient = useQueryClient();
410:     const { showSuccess, showError } = useMuiSnackbar();
411: 
412:     const { register, handleSubmit, blogState: { errors }, reset } = useBlog<UserBlogData>({
413:         resolver: zodResolver(userSchema),
414:         defaultValues: {
415:             username: '',
416:             email: '',
417:             firstName: '',
418:             lastName: '',
419:         },
420:     });
421: 
422:     const createMutation = useMutation({
423:         mutationFn: (data: UserBlogData) => userApi.createUser(data),
424: 
425:         onSuccess: () => {
426:             queryClient.invalidateQueries({ queryKey: ['users'] });
427:             showSuccess('User created successfully');
428:             reset();
429:             onSuccess?.();
430:         },
431: 
432:         onError: () => {
433:             showError('Failed to create user');
434:         },
435:     });
436: 
437:     const onSubmit = (data: UserBlogData) => {
438:         createMutation.mutate(data);
439:     };
440: 
441:     return (
442:         <Paper sx={{ p: 3, maxWidth: 500 }}>
443:             <blog onSubmit={handleSubmit(onSubmit)}>
444:                 <Box sx={{ display: 'flex', flexDirection: 'column', gap: 2 }}>
445:                     <TextField
446:                         {...register('username')}
447:                         label='Username'
448:                         error={!!errors.username}
449:                         helperText={errors.username?.message}
450:                         fullWidth
451:                     />
452: 
453:                     <TextField
454:                         {...register('email')}
455:                         label='Email'
456:                         type='email'
457:                         error={!!errors.email}
458:                         helperText={errors.email?.message}
459:                         fullWidth
460:                     />
461: 
462:                     <TextField
463:                         {...register('firstName')}
464:                         label='First Name'
465:                         error={!!errors.firstName}
466:                         helperText={errors.firstName?.message}
467:                         fullWidth
468:                     />
469: 
470:                     <TextField
471:                         {...register('lastName')}
472:                         label='Last Name'
473:                         error={!!errors.lastName}
474:                         helperText={errors.lastName?.message}
475:                         fullWidth
476:                     />
477: 
478:                     <Button
479:                         type='submit'
480:                         variant='contained'
481:                         disabled={createMutation.isPending}
482:                     >
483:                         {createMutation.isPending ? 'Creating...' : 'Create User'}
484:                     </Button>
485:                 </Box>
486:             </blog>
487:         </Paper>
488:     );
489: };
490: 
491: export default CreateUserBlog;
492: ```
493: 
494: ---
495: 
496: ## Example 2: Parent Container with Lazy Loading
497: 
498: ```typescript
499: import React from 'react';
500: import { Box } from '@mui/material';
501: import { SuspenseLoader } from '~components/SuspenseLoader';
502: 
503: // Lazy load heavy components
504: const UserList = React.lazy(() => import('./UserList'));
505: const UserStats = React.lazy(() => import('./UserStats'));
506: const ActivityFeed = React.lazy(() => import('./ActivityFeed'));
507: 
508: export const UserDashboard: React.FC = () => {
509:     return (
510:         <Box sx={{ p: 2 }}>
511:             <SuspenseLoader>
512:                 <UserStats />
513:             </SuspenseLoader>
514: 
515:             <Box sx={{ display: 'flex', gap: 2, mt: 2 }}>
516:                 <Box sx={{ flex: 2 }}>
517:                     <SuspenseLoader>
518:                         <UserList />
519:                     </SuspenseLoader>
520:                 </Box>
521: 
522:                 <Box sx={{ flex: 1 }}>
523:                     <SuspenseLoader>
524:                         <ActivityFeed />
525:                     </SuspenseLoader>
526:                 </Box>
527:             </Box>
528:         </Box>
529:     );
530: };
531: 
532: export default UserDashboard;
533: ```
534: 
535: **Benefits:**
536: - Each section loads independently
537: - User sees partial content sooner
538: - Better perceived perblogance
539: 
540: ---
541: 
542: ## Example 3: Cache-First Strategy Implementation
543: 
544: Complete example based on useSuspensePost.ts:
545: 
546: ```typescript
547: import { useSuspenseQuery, useQueryClient } from '@tanstack/react-query';
548: import { postApi } from '../api/postApi';
549: import type { Post } from '../types';
550: 
551: /**
552:  * Smart post hook with cache-first strategy
553:  * Reuses data from grid cache when available
554:  */
555: export function useSuspensePost(blogId: number, postId: number) {
556:     const queryClient = useQueryClient();
557: 
558:     return useSuspenseQuery<Post, Error>({
559:         queryKey: ['post', blogId, postId],
560:         queryFn: async () => {
561:             // Strategy 1: Check grid cache first (avoids API call)
562:             const gridCache = queryClient.getQueryData<{ rows: Post[] }>([
563:                 'posts-v2',
564:                 blogId,
565:                 'summary'
566:             ]) || queryClient.getQueryData<{ rows: Post[] }>([
567:                 'posts-v2',
568:                 blogId,
569:                 'flat'
570:             ]);
571: 
572:             if (gridCache?.rows) {
573:                 const cached = gridCache.rows.find(
574:                     (row) => row.S_ID === postId
575:                 );
576: 
577:                 if (cached) {
578:                     return cached;  // Return from cache - no API call!
579:                 }
580:             }
581: 
582:             // Strategy 2: Not in cache, fetch from API
583:             return postApi.getPost(blogId, postId);
584:         },
585:         staleTime: 5 * 60 * 1000,       // Fresh for 5 minutes
586:         gcTime: 10 * 60 * 1000,          // Cache for 10 minutes
587:         refetchOnWindowFocus: false,     // Don't refetch on focus
588:     });
589: }
590: ```
591: 
592: **Why this pattern:**
593: - Checks grid cache before API
594: - Instant data if user came from grid
595: - Falls back to API if not cached
596: - Configurable cache times
597: 
598: ---
599: 
600: ## Example 4: Complete Route File
601: 
602: ```typescript
603: /**
604:  * Project catalog route
605:  * Path: /project-catalog
606:  */
607: 
608: import { createFileRoute } from '@tanstack/react-router';
609: import { lazy } from 'react';
610: 
611: // Lazy load the PostTable component
612: const PostTable = lazy(() =>
613:     import('@/features/posts/components/PostTable').then(
614:         (module) => ({ default: module.PostTable })
615:     )
616: );
617: 
618: // Route constants
619: const PROJECT_CATALOG_FORM_ID = 744;
620: const PROJECT_CATALOG_PROJECT_ID = 225;
621: 
622: export const Route = createFileRoute('/project-catalog/')({
623:     component: ProjectCatalogPage,
624:     loader: () => ({
625:         crumb: 'Projects',  // Breadcrumb title
626:     }),
627: });
628: 
629: function ProjectCatalogPage() {
630:     return (
631:         <PostTable
632:             blogId={PROJECT_CATALOG_FORM_ID}
633:             projectId={PROJECT_CATALOG_PROJECT_ID}
634:             tableType='active_projects'
635:             title='Blog Dashboard'
636:         />
637:     );
638: }
639: 
640: export default ProjectCatalogPage;
641: ```
642: 
643: ---
644: 
645: ## Example 5: Dialog with Blog
646: 
647: ```typescript
648: import React from 'react';
649: import {
650:     Dialog,
651:     DialogTitle,
652:     DialogContent,
653:     DialogActions,
654:     Button,
655:     TextField,
656:     Box,
657:     IconButton,
658: } from '@mui/material';
659: import { Close, PersonAdd } from '@mui/icons-material';
660: import { useBlog } from 'react-hook-blog';
661: import { zodResolver } from '@hookblog/resolvers/zod';
662: import { z } from 'zod';
663: 
664: const blogSchema = z.object({
665:     name: z.string().min(1),
666:     email: z.string().email(),
667: });
668: 
669: type BlogData = z.infer<typeof blogSchema>;
670: 
671: interface AddUserDialogProps {
672:     open: boolean;
673:     onClose: () => void;
674:     onSubmit: (data: BlogData) => Promise<void>;
675: }
676: 
677: export const AddUserDialog: React.FC<AddUserDialogProps> = ({
678:     open,
679:     onClose,
680:     onSubmit,
681: }) => {
682:     const { register, handleSubmit, blogState: { errors }, reset } = useBlog<BlogData>({
683:         resolver: zodResolver(blogSchema),
684:     });
685: 
686:     const handleClose = () => {
687:         reset();
688:         onClose();
689:     };
690: 
691:     const handleBlogSubmit = async (data: BlogData) => {
692:         await onSubmit(data);
693:         handleClose();
694:     };
695: 
696:     return (
697:         <Dialog open={open} onClose={handleClose} maxWidth='sm' fullWidth>
698:             <DialogTitle>
699:                 <Box sx={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between' }}>
700:                     <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
701:                         <PersonAdd color='primary' />
702:                         Add User
703:                     </Box>
704:                     <IconButton onClick={handleClose} size='small'>
705:                         <Close />
706:                     </IconButton>
707:                 </Box>
708:             </DialogTitle>
709: 
710:             <blog onSubmit={handleSubmit(handleBlogSubmit)}>
711:                 <DialogContent>
712:                     <Box sx={{ display: 'flex', flexDirection: 'column', gap: 2 }}>
713:                         <TextField
714:                             {...register('name')}
715:                             label='Name'
716:                             error={!!errors.name}
717:                             helperText={errors.name?.message}
718:                             fullWidth
719:                             autoFocus
720:                         />
721: 
722:                         <TextField
723:                             {...register('email')}
724:                             label='Email'
725:                             type='email'
726:                             error={!!errors.email}
727:                             helperText={errors.email?.message}
728:                             fullWidth
729:                         />
730:                     </Box>
731:                 </DialogContent>
732: 
733:                 <DialogActions>
734:                     <Button onClick={handleClose}>Cancel</Button>
735:                     <Button type='submit' variant='contained'>
736:                         Add User
737:                     </Button>
738:                 </DialogActions>
739:             </blog>
740:         </Dialog>
741:     );
742: };
743: ```
744: 
745: ---
746: 
747: ## Example 6: Parallel Data Fetching
748: 
749: ```typescript
750: import React from 'react';
751: import { Box, Grid, Paper } from '@mui/material';
752: import { useSuspenseQueries } from '@tanstack/react-query';
753: import { userApi } from '../api/userApi';
754: import { statsApi } from '../api/statsApi';
755: import { activityApi } from '../api/activityApi';
756: 
757: export const Dashboard: React.FC = () => {
758:     // Fetch all data in parallel with Suspense
759:     const [statsQuery, usersQuery, activityQuery] = useSuspenseQueries({
760:         queries: [
761:             {
762:                 queryKey: ['stats'],
763:                 queryFn: () => statsApi.getStats(),
764:             },
765:             {
766:                 queryKey: ['users', 'active'],
767:                 queryFn: () => userApi.getActiveUsers(),
768:             },
769:             {
770:                 queryKey: ['activity', 'recent'],
771:                 queryFn: () => activityApi.getRecent(),
772:             },
773:         ],
774:     });
775: 
776:     return (
777:         <Box sx={{ p: 2 }}>
778:             <Grid container spacing={2}>
779:                 <Grid size={{ xs: 12, md: 4 }}>
780:                     <Paper sx={{ p: 2 }}>
781:                         <h3>Stats</h3>
782:                         <p>Total: {statsQuery.data.total}</p>
783:                     </Paper>
784:                 </Grid>
785: 
786:                 <Grid size={{ xs: 12, md: 4 }}>
787:                     <Paper sx={{ p: 2 }}>
788:                         <h3>Active Users</h3>
789:                         <p>Count: {usersQuery.data.length}</p>
790:                     </Paper>
791:                 </Grid>
792: 
793:                 <Grid size={{ xs: 12, md: 4 }}>
794:                     <Paper sx={{ p: 2 }}>
795:                         <h3>Recent Activity</h3>
796:                         <p>Events: {activityQuery.data.length}</p>
797:                     </Paper>
798:                 </Grid>
799:             </Grid>
800:         </Box>
801:     );
802: };
803: 
804: // Usage with Suspense
805: <SuspenseLoader>
806:     <Dashboard />
807: </SuspenseLoader>
808: ```
809: 
810: ---
811: 
812: ## Example 7: Optimistic Update
813: 
814: ```typescript
815: import { useMutation, useQueryClient } from '@tanstack/react-query';
816: import type { User } from '../types';
817: 
818: export const useToggleUserStatus = () => {
819:     const queryClient = useQueryClient();
820: 
821:     return useMutation({
822:         mutationFn: (userId: string) => userApi.toggleStatus(userId),
823: 
824:         // Optimistic update
825:         onMutate: async (userId) => {
826:             // Cancel outgoing refetches
827:             await queryClient.cancelQueries({ queryKey: ['users'] });
828: 
829:             // Snapshot previous value
830:             const previousUsers = queryClient.getQueryData<User[]>(['users']);
831: 
832:             // Optimistically update UI
833:             queryClient.setQueryData<User[]>(['users'], (old) => {
834:                 return old?.map(user =>
835:                     user.id === userId
836:                         ? { ...user, active: !user.active }
837:                         : user
838:                 ) || [];
839:             });
840: 
841:             return { previousUsers };
842:         },
843: 
844:         // Rollback on error
845:         onError: (err, userId, context) => {
846:             queryClient.setQueryData(['users'], context?.previousUsers);
847:         },
848: 
849:         // Refetch after mutation
850:         onSettled: () => {
851:             queryClient.invalidateQueries({ queryKey: ['users'] });
852:         },
853:     });
854: };
855: ```
856: 
857: ---
858: 
859: ## Summary
860: 
861: **Key Takeaways:**
862: 
863: 1. **Component Pattern**: React.FC + lazy + Suspense + useSuspenseQuery
864: 2. **Feature Structure**: Organized subdirectories (api/, components/, hooks/, etc.)
865: 3. **Routing**: Folder-based with lazy loading
866: 4. **Data Fetching**: useSuspenseQuery with cache-first strategy
867: 5. **Blogs**: React Hook Blog + Zod validation
868: 6. **Error Handling**: useMuiSnackbar + onError callbacks
869: 7. **Perblogance**: useMemo, useCallback, React.memo, debouncing
870: 8. **Styling**: Inline <100 lines, sx prop, MUI v7 syntax
871: 
872: **See other resources for detailed explanations of each pattern.**
````

## File: typescript/references/loading-and-error-states.md
````markdown
  1: # Loading & Error States
  2: 
  3: **CRITICAL**: Proper loading and error state handling prevents layout shift and provides better user experience.
  4: 
  5: ---
  6: 
  7: ## ⚠️ CRITICAL RULE: Never Use Early Returns
  8: 
  9: ### The Problem
 10: 
 11: ```typescript
 12: // ❌ NEVER DO THIS - Early return with loading spinner
 13: const Component = () => {
 14:     const { data, isLoading } = useQuery();
 15: 
 16:     // WRONG: This causes layout shift and poor UX
 17:     if (isLoading) {
 18:         return <LoadingSpinner />;
 19:     }
 20: 
 21:     return <Content data={data} />;
 22: };
 23: ```
 24: 
 25: **Why this is bad:**
 26: 1. **Layout Shift**: Content position jumps when loading completes
 27: 2. **CLS (Cumulative Layout Shift)**: Poor Core Web Vital score
 28: 3. **Jarring UX**: Page structure changes suddenly
 29: 4. **Lost Scroll Position**: User loses place on page
 30: 
 31: ### The Solutions
 32: 
 33: **Option 1: SuspenseLoader (PREFERRED for new components)**
 34: 
 35: ```typescript
 36: import { SuspenseLoader } from '~components/SuspenseLoader';
 37: 
 38: const HeavyComponent = React.lazy(() => import('./HeavyComponent'));
 39: 
 40: export const MyComponent: React.FC = () => {
 41:     return (
 42:         <SuspenseLoader>
 43:             <HeavyComponent />
 44:         </SuspenseLoader>
 45:     );
 46: };
 47: ```
 48: 
 49: **Option 2: LoadingOverlay (for legacy useQuery patterns)**
 50: 
 51: ```typescript
 52: import { LoadingOverlay } from '~components/LoadingOverlay';
 53: 
 54: export const MyComponent: React.FC = () => {
 55:     const { data, isLoading } = useQuery({ ... });
 56: 
 57:     return (
 58:         <LoadingOverlay loading={isLoading}>
 59:             <Content data={data} />
 60:         </LoadingOverlay>
 61:     );
 62: };
 63: ```
 64: 
 65: ---
 66: 
 67: ## SuspenseLoader Component
 68: 
 69: ### What It Does
 70: 
 71: - Shows loading indicator while lazy components load
 72: - Smooth fade-in animation
 73: - Prevents layout shift
 74: - Consistent loading experience across app
 75: 
 76: ### Import
 77: 
 78: ```typescript
 79: import { SuspenseLoader } from '~components/SuspenseLoader';
 80: // Or
 81: import { SuspenseLoader } from '@/components/SuspenseLoader';
 82: ```
 83: 
 84: ### Basic Usage
 85: 
 86: ```typescript
 87: <SuspenseLoader>
 88:     <LazyLoadedComponent />
 89: </SuspenseLoader>
 90: ```
 91: 
 92: ### With useSuspenseQuery
 93: 
 94: ```typescript
 95: import { useSuspenseQuery } from '@tanstack/react-query';
 96: import { SuspenseLoader } from '~components/SuspenseLoader';
 97: 
 98: const Inner: React.FC = () => {
 99:     // No isLoading needed!
100:     const { data } = useSuspenseQuery({
101:         queryKey: ['data'],
102:         queryFn: () => api.getData(),
103:     });
104: 
105:     return <Display data={data} />;
106: };
107: 
108: // Outer component wraps in Suspense
109: export const Outer: React.FC = () => {
110:     return (
111:         <SuspenseLoader>
112:             <Inner />
113:         </SuspenseLoader>
114:     );
115: };
116: ```
117: 
118: ### Multiple Suspense Boundaries
119: 
120: **Pattern**: Separate loading for independent sections
121: 
122: ```typescript
123: export const Dashboard: React.FC = () => {
124:     return (
125:         <Box>
126:             <SuspenseLoader>
127:                 <Header />
128:             </SuspenseLoader>
129: 
130:             <SuspenseLoader>
131:                 <MainContent />
132:             </SuspenseLoader>
133: 
134:             <SuspenseLoader>
135:                 <Sidebar />
136:             </SuspenseLoader>
137:         </Box>
138:     );
139: };
140: ```
141: 
142: **Benefits:**
143: - Each section loads independently
144: - User sees partial content sooner
145: - Better perceived performance
146: 
147: ### Nested Suspense
148: 
149: ```typescript
150: export const ParentComponent: React.FC = () => {
151:     return (
152:         <SuspenseLoader>
153:             {/* Parent suspends while loading */}
154:             <ParentContent>
155:                 <SuspenseLoader>
156:                     {/* Nested suspense for child */}
157:                     <ChildComponent />
158:                 </SuspenseLoader>
159:             </ParentContent>
160:         </SuspenseLoader>
161:     );
162: };
163: ```
164: 
165: ---
166: 
167: ## LoadingOverlay Component
168: 
169: ### When to Use
170: 
171: - Legacy components with `useQuery` (not refactored to Suspense yet)
172: - Overlay loading state needed
173: - Can't use Suspense boundaries
174: 
175: ### Usage
176: 
177: ```typescript
178: import { LoadingOverlay } from '~components/LoadingOverlay';
179: 
180: export const MyComponent: React.FC = () => {
181:     const { data, isLoading } = useQuery({
182:         queryKey: ['data'],
183:         queryFn: () => api.getData(),
184:     });
185: 
186:     return (
187:         <LoadingOverlay loading={isLoading}>
188:             <Box sx={{ p: 2 }}>
189:                 {data && <Content data={data} />}
190:             </Box>
191:         </LoadingOverlay>
192:     );
193: };
194: ```
195: 
196: **What it does:**
197: - Shows semi-transparent overlay with spinner
198: - Content area reserved (no layout shift)
199: - Prevents interaction while loading
200: 
201: ---
202: 
203: ## Error Handling
204: 
205: ### useMuiSnackbar Hook (REQUIRED)
206: 
207: **NEVER use react-toastify** - Project standard is MUI Snackbar
208: 
209: ```typescript
210: import { useMuiSnackbar } from '@/hooks/useMuiSnackbar';
211: 
212: export const MyComponent: React.FC = () => {
213:     const { showSuccess, showError, showInfo, showWarning } = useMuiSnackbar();
214: 
215:     const handleAction = async () => {
216:         try {
217:             await api.doSomething();
218:             showSuccess('Operation completed successfully');
219:         } catch (error) {
220:             showError('Operation failed');
221:         }
222:     };
223: 
224:     return <Button onClick={handleAction}>Do Action</Button>;
225: };
226: ```
227: 
228: **Available Methods:**
229: - `showSuccess(message)` - Green success message
230: - `showError(message)` - Red error message
231: - `showWarning(message)` - Orange warning message
232: - `showInfo(message)` - Blue info message
233: 
234: ### TanStack Query Error Callbacks
235: 
236: ```typescript
237: import { useSuspenseQuery } from '@tanstack/react-query';
238: import { useMuiSnackbar } from '@/hooks/useMuiSnackbar';
239: 
240: export const MyComponent: React.FC = () => {
241:     const { showError } = useMuiSnackbar();
242: 
243:     const { data } = useSuspenseQuery({
244:         queryKey: ['data'],
245:         queryFn: () => api.getData(),
246: 
247:         // Handle errors
248:         onError: (error) => {
249:             showError('Failed to load data');
250:             console.error('Query error:', error);
251:         },
252:     });
253: 
254:     return <Content data={data} />;
255: };
256: ```
257: 
258: ### Error Boundaries
259: 
260: ```typescript
261: import { ErrorBoundary } from 'react-error-boundary';
262: 
263: function ErrorFallback({ error, resetErrorBoundary }) {
264:     return (
265:         <Box sx={{ p: 4, textAlign: 'center' }}>
266:             <Typography variant='h5' color='error'>
267:                 Something went wrong
268:             </Typography>
269:             <Typography>{error.message}</Typography>
270:             <Button onClick={resetErrorBoundary}>Try Again</Button>
271:         </Box>
272:     );
273: }
274: 
275: export const MyPage: React.FC = () => {
276:     return (
277:         <ErrorBoundary
278:             FallbackComponent={ErrorFallback}
279:             onError={(error) => console.error('Boundary caught:', error)}
280:         >
281:             <SuspenseLoader>
282:                 <ComponentThatMightError />
283:             </SuspenseLoader>
284:         </ErrorBoundary>
285:     );
286: };
287: ```
288: 
289: ---
290: 
291: ## Complete Examples
292: 
293: ### Example 1: Modern Component with Suspense
294: 
295: ```typescript
296: import React from 'react';
297: import { Box, Paper } from '@mui/material';
298: import { useSuspenseQuery } from '@tanstack/react-query';
299: import { SuspenseLoader } from '~components/SuspenseLoader';
300: import { myFeatureApi } from '../api/myFeatureApi';
301: 
302: // Inner component uses useSuspenseQuery
303: const InnerComponent: React.FC<{ id: number }> = ({ id }) => {
304:     const { data } = useSuspenseQuery({
305:         queryKey: ['entity', id],
306:         queryFn: () => myFeatureApi.getEntity(id),
307:     });
308: 
309:     // data is always defined - no isLoading needed!
310:     return (
311:         <Paper sx={{ p: 2 }}>
312:             <h2>{data.title}</h2>
313:             <p>{data.description}</p>
314:         </Paper>
315:     );
316: };
317: 
318: // Outer component provides Suspense boundary
319: export const OuterComponent: React.FC<{ id: number }> = ({ id }) => {
320:     return (
321:         <Box>
322:             <SuspenseLoader>
323:                 <InnerComponent id={id} />
324:             </SuspenseLoader>
325:         </Box>
326:     );
327: };
328: 
329: export default OuterComponent;
330: ```
331: 
332: ### Example 2: Legacy Pattern with LoadingOverlay
333: 
334: ```typescript
335: import React from 'react';
336: import { Box } from '@mui/material';
337: import { useQuery } from '@tanstack/react-query';
338: import { LoadingOverlay } from '~components/LoadingOverlay';
339: import { myFeatureApi } from '../api/myFeatureApi';
340: 
341: export const LegacyComponent: React.FC<{ id: number }> = ({ id }) => {
342:     const { data, isLoading, error } = useQuery({
343:         queryKey: ['entity', id],
344:         queryFn: () => myFeatureApi.getEntity(id),
345:     });
346: 
347:     return (
348:         <LoadingOverlay loading={isLoading}>
349:             <Box sx={{ p: 2 }}>
350:                 {error && <ErrorDisplay error={error} />}
351:                 {data && <Content data={data} />}
352:             </Box>
353:         </LoadingOverlay>
354:     );
355: };
356: ```
357: 
358: ### Example 3: Error Handling with Snackbar
359: 
360: ```typescript
361: import React from 'react';
362: import { useSuspenseQuery, useMutation, useQueryClient } from '@tanstack/react-query';
363: import { Button } from '@mui/material';
364: import { useMuiSnackbar } from '@/hooks/useMuiSnackbar';
365: import { myFeatureApi } from '../api/myFeatureApi';
366: 
367: export const EntityEditor: React.FC<{ id: number }> = ({ id }) => {
368:     const queryClient = useQueryClient();
369:     const { showSuccess, showError } = useMuiSnackbar();
370: 
371:     const { data } = useSuspenseQuery({
372:         queryKey: ['entity', id],
373:         queryFn: () => myFeatureApi.getEntity(id),
374:         onError: () => {
375:             showError('Failed to load entity');
376:         },
377:     });
378: 
379:     const updateMutation = useMutation({
380:         mutationFn: (updates) => myFeatureApi.update(id, updates),
381: 
382:         onSuccess: () => {
383:             queryClient.invalidateQueries({ queryKey: ['entity', id] });
384:             showSuccess('Entity updated successfully');
385:         },
386: 
387:         onError: () => {
388:             showError('Failed to update entity');
389:         },
390:     });
391: 
392:     return (
393:         <Button onClick={() => updateMutation.mutate({ name: 'New' })}>
394:             Update
395:         </Button>
396:     );
397: };
398: ```
399: 
400: ---
401: 
402: ## Loading State Anti-Patterns
403: 
404: ### ❌ What NOT to Do
405: 
406: ```typescript
407: // ❌ NEVER - Early return
408: if (isLoading) {
409:     return <CircularProgress />;
410: }
411: 
412: // ❌ NEVER - Conditional rendering
413: {isLoading ? <Spinner /> : <Content />}
414: 
415: // ❌ NEVER - Layout changes
416: if (isLoading) {
417:     return (
418:         <Box sx={{ height: 100 }}>
419:             <Spinner />
420:         </Box>
421:     );
422: }
423: return (
424:     <Box sx={{ height: 500 }}>  // Different height!
425:         <Content />
426:     </Box>
427: );
428: ```
429: 
430: ### ✅ What TO Do
431: 
432: ```typescript
433: // ✅ BEST - useSuspenseQuery + SuspenseLoader
434: <SuspenseLoader>
435:     <ComponentWithSuspenseQuery />
436: </SuspenseLoader>
437: 
438: // ✅ ACCEPTABLE - LoadingOverlay
439: <LoadingOverlay loading={isLoading}>
440:     <Content />
441: </LoadingOverlay>
442: 
443: // ✅ OK - Inline skeleton with same layout
444: <Box sx={{ height: 500 }}>
445:     {isLoading ? <Skeleton variant='rectangular' height='100%' /> : <Content />}
446: </Box>
447: ```
448: 
449: ---
450: 
451: ## Skeleton Loading (Alternative)
452: 
453: ### MUI Skeleton Component
454: 
455: ```typescript
456: import { Skeleton, Box } from '@mui/material';
457: 
458: export const MyComponent: React.FC = () => {
459:     const { data, isLoading } = useQuery({ ... });
460: 
461:     return (
462:         <Box sx={{ p: 2 }}>
463:             {isLoading ? (
464:                 <>
465:                     <Skeleton variant='text' width={200} height={40} />
466:                     <Skeleton variant='rectangular' width='100%' height={200} />
467:                     <Skeleton variant='text' width='100%' />
468:                 </>
469:             ) : (
470:                 <>
471:                     <Typography variant='h5'>{data.title}</Typography>
472:                     <img src={data.image} />
473:                     <Typography>{data.description}</Typography>
474:                 </>
475:             )}
476:         </Box>
477:     );
478: };
479: ```
480: 
481: **Key**: Skeleton must have **same layout** as actual content (no shift)
482: 
483: ---
484: 
485: ## Summary
486: 
487: **Loading States:**
488: - ✅ **PREFERRED**: SuspenseLoader + useSuspenseQuery (modern pattern)
489: - ✅ **ACCEPTABLE**: LoadingOverlay (legacy pattern)
490: - ✅ **OK**: Skeleton with same layout
491: - ❌ **NEVER**: Early returns or conditional layout
492: 
493: **Error Handling:**
494: - ✅ **ALWAYS**: useMuiSnackbar for user feedback
495: - ❌ **NEVER**: react-toastify
496: - ✅ Use onError callbacks in queries/mutations
497: - ✅ Error boundaries for component-level errors
498: 
499: **See Also:**
500: - [component-patterns.md](component-patterns.md) - Suspense integration
501: - [data-fetching.md](data-fetching.md) - useSuspenseQuery details
````

## File: typescript/references/routing-and-controllers.md
````markdown
  1: # Routing and Controllers - Best Practices
  2: 
  3: Complete guide to clean route definitions and controller patterns.
  4: 
  5: ## Table of Contents
  6: 
  7: - [Routes: Routing Only](#routes-routing-only)
  8: - [BaseController Pattern](#basecontroller-pattern)
  9: - [Good Examples](#good-examples)
 10: - [Anti-Patterns](#anti-patterns)
 11: - [Refactoring Guide](#refactoring-guide)
 12: - [Error Handling](#error-handling)
 13: - [HTTP Status Codes](#http-status-codes)
 14: 
 15: ---
 16: 
 17: ## Routes: Routing Only
 18: 
 19: ### The Golden Rule
 20: 
 21: **Routes should ONLY:**
 22: - ✅ Define route paths
 23: - ✅ Register middleware
 24: - ✅ Delegate to controllers
 25: 
 26: **Routes should NEVER:**
 27: - ❌ Contain business logic
 28: - ❌ Access database directly
 29: - ❌ Implement validation logic (use Zod + controller)
 30: - ❌ Format complex responses
 31: - ❌ Handle complex error scenarios
 32: 
 33: ### Clean Route Pattern
 34: 
 35: ```typescript
 36: // routes/userRoutes.ts
 37: import { Router } from 'express';
 38: import { UserController } from '../controllers/UserController';
 39: import { SSOMiddlewareClient } from '../middleware/SSOMiddleware';
 40: import { auditMiddleware } from '../middleware/auditMiddleware';
 41: 
 42: const router = Router();
 43: const controller = new UserController();
 44: 
 45: // ✅ CLEAN: Route definition only
 46: router.get('/:id',
 47:     SSOMiddlewareClient.verifyLoginStatus,
 48:     auditMiddleware,
 49:     async (req, res) => controller.getUser(req, res)
 50: );
 51: 
 52: router.post('/',
 53:     SSOMiddlewareClient.verifyLoginStatus,
 54:     auditMiddleware,
 55:     async (req, res) => controller.createUser(req, res)
 56: );
 57: 
 58: router.put('/:id',
 59:     SSOMiddlewareClient.verifyLoginStatus,
 60:     auditMiddleware,
 61:     async (req, res) => controller.updateUser(req, res)
 62: );
 63: 
 64: export default router;
 65: ```
 66: 
 67: **Key Points:**
 68: - Each route: method, path, middleware chain, controller delegation
 69: - No try-catch needed (controller handles errors)
 70: - Clean, readable, maintainable
 71: - Easy to see all endpoints at a glance
 72: 
 73: ---
 74: 
 75: ## BaseController Pattern
 76: 
 77: ### Why BaseController?
 78: 
 79: **Benefits:**
 80: - Consistent error handling across all controllers
 81: - Automatic Sentry integration
 82: - Standardized response formats
 83: - Reusable helper methods
 84: - Performance tracking utilities
 85: - Logging and breadcrumb helpers
 86: 
 87: ### BaseController Pattern (Template)
 88: 
 89: **File:** `/email/src/controllers/BaseController.ts`
 90: 
 91: ```typescript
 92: import * as Sentry from '@sentry/node';
 93: import { Response } from 'express';
 94: 
 95: export abstract class BaseController {
 96:     /**
 97:      * Handle errors with Sentry integration
 98:      */
 99:     protected handleError(
100:         error: unknown,
101:         res: Response,
102:         context: string,
103:         statusCode = 500
104:     ): void {
105:         Sentry.withScope((scope) => {
106:             scope.setTag('controller', this.constructor.name);
107:             scope.setTag('operation', context);
108:             scope.setUser({ id: res.locals?.claims?.userId });
109: 
110:             if (error instanceof Error) {
111:                 scope.setContext('error_details', {
112:                     message: error.message,
113:                     stack: error.stack,
114:                 });
115:             }
116: 
117:             Sentry.captureException(error);
118:         });
119: 
120:         res.status(statusCode).json({
121:             success: false,
122:             error: {
123:                 message: error instanceof Error ? error.message : 'An error occurred',
124:                 code: statusCode,
125:             },
126:         });
127:     }
128: 
129:     /**
130:      * Handle success responses
131:      */
132:     protected handleSuccess<T>(
133:         res: Response,
134:         data: T,
135:         message?: string,
136:         statusCode = 200
137:     ): void {
138:         res.status(statusCode).json({
139:             success: true,
140:             message,
141:             data,
142:         });
143:     }
144: 
145:     /**
146:      * Performance tracking wrapper
147:      */
148:     protected async withTransaction<T>(
149:         name: string,
150:         operation: string,
151:         callback: () => Promise<T>
152:     ): Promise<T> {
153:         return await Sentry.startSpan(
154:             { name, op: operation },
155:             callback
156:         );
157:     }
158: 
159:     /**
160:      * Validate required fields
161:      */
162:     protected validateRequest(
163:         required: string[],
164:         actual: Record<string, any>,
165:         res: Response
166:     ): boolean {
167:         const missing = required.filter((field) => !actual[field]);
168: 
169:         if (missing.length > 0) {
170:             Sentry.captureMessage(
171:                 `Missing required fields: ${missing.join(', ')}`,
172:                 'warning'
173:             );
174: 
175:             res.status(400).json({
176:                 success: false,
177:                 error: {
178:                     message: 'Missing required fields',
179:                     code: 'VALIDATION_ERROR',
180:                     details: { missing },
181:                 },
182:             });
183:             return false;
184:         }
185:         return true;
186:     }
187: 
188:     /**
189:      * Logging helpers
190:      */
191:     protected logInfo(message: string, context?: Record<string, any>): void {
192:         Sentry.addBreadcrumb({
193:             category: this.constructor.name,
194:             message,
195:             level: 'info',
196:             data: context,
197:         });
198:     }
199: 
200:     protected logWarning(message: string, context?: Record<string, any>): void {
201:         Sentry.captureMessage(message, {
202:             level: 'warning',
203:             tags: { controller: this.constructor.name },
204:             extra: context,
205:         });
206:     }
207: 
208:     /**
209:      * Add Sentry breadcrumb
210:      */
211:     protected addBreadcrumb(
212:         message: string,
213:         category: string,
214:         data?: Record<string, any>
215:     ): void {
216:         Sentry.addBreadcrumb({ message, category, level: 'info', data });
217:     }
218: 
219:     /**
220:      * Capture custom metric
221:      */
222:     protected captureMetric(name: string, value: number, unit: string): void {
223:         Sentry.metrics.gauge(name, value, { unit });
224:     }
225: }
226: ```
227: 
228: ### Using BaseController
229: 
230: ```typescript
231: // controllers/UserController.ts
232: import { Request, Response } from 'express';
233: import { BaseController } from './BaseController';
234: import { UserService } from '../services/userService';
235: import { createUserSchema } from '../validators/userSchemas';
236: 
237: export class UserController extends BaseController {
238:     private userService: UserService;
239: 
240:     constructor() {
241:         super();
242:         this.userService = new UserService();
243:     }
244: 
245:     async getUser(req: Request, res: Response): Promise<void> {
246:         try {
247:             this.addBreadcrumb('Fetching user', 'user_controller', { userId: req.params.id });
248: 
249:             const user = await this.userService.findById(req.params.id);
250: 
251:             if (!user) {
252:                 return this.handleError(
253:                     new Error('User not found'),
254:                     res,
255:                     'getUser',
256:                     404
257:                 );
258:             }
259: 
260:             this.handleSuccess(res, user);
261:         } catch (error) {
262:             this.handleError(error, res, 'getUser');
263:         }
264:     }
265: 
266:     async createUser(req: Request, res: Response): Promise<void> {
267:         try {
268:             // Validate input
269:             const validated = createUserSchema.parse(req.body);
270: 
271:             // Track performance
272:             const user = await this.withTransaction(
273:                 'user.create',
274:                 'db.query',
275:                 () => this.userService.create(validated)
276:             );
277: 
278:             this.handleSuccess(res, user, 'User created successfully', 201);
279:         } catch (error) {
280:             this.handleError(error, res, 'createUser');
281:         }
282:     }
283: 
284:     async updateUser(req: Request, res: Response): Promise<void> {
285:         try {
286:             const validated = updateUserSchema.parse(req.body);
287:             const user = await this.userService.update(req.params.id, validated);
288:             this.handleSuccess(res, user, 'User updated');
289:         } catch (error) {
290:             this.handleError(error, res, 'updateUser');
291:         }
292:     }
293: }
294: ```
295: 
296: **Benefits:**
297: - Consistent error handling
298: - Automatic Sentry integration
299: - Performance tracking
300: - Clean, readable code
301: - Easy to test
302: 
303: ---
304: 
305: ## Good Examples
306: 
307: ### Example 1: Email Notification Routes (Excellent ✅)
308: 
309: **File:** `/email/src/routes/notificationRoutes.ts`
310: 
311: ```typescript
312: import { Router } from 'express';
313: import { NotificationController } from '../controllers/NotificationController';
314: import { SSOMiddlewareClient } from '../middleware/SSOMiddleware';
315: 
316: const router = Router();
317: const controller = new NotificationController();
318: 
319: // ✅ EXCELLENT: Clean delegation
320: router.get('/',
321:     SSOMiddlewareClient.verifyLoginStatus,
322:     async (req, res) => controller.getNotifications(req, res)
323: );
324: 
325: router.post('/',
326:     SSOMiddlewareClient.verifyLoginStatus,
327:     async (req, res) => controller.createNotification(req, res)
328: );
329: 
330: router.put('/:id/read',
331:     SSOMiddlewareClient.verifyLoginStatus,
332:     async (req, res) => controller.markAsRead(req, res)
333: );
334: 
335: export default router;
336: ```
337: 
338: **What Makes This Excellent:**
339: - Zero business logic in routes
340: - Clear middleware chain
341: - Consistent pattern
342: - Easy to understand
343: 
344: ### Example 2: Proxy Routes with Validation (Good ✅)
345: 
346: **File:** `/form/src/routes/proxyRoutes.ts`
347: 
348: ```typescript
349: import { z } from 'zod';
350: 
351: const createProxySchema = z.object({
352:     originalUserID: z.string().min(1),
353:     proxyUserID: z.string().min(1),
354:     startsAt: z.string().datetime(),
355:     expiresAt: z.string().datetime(),
356: });
357: 
358: router.post('/',
359:     SSOMiddlewareClient.verifyLoginStatus,
360:     async (req, res) => {
361:         try {
362:             const validated = createProxySchema.parse(req.body);
363:             const proxy = await proxyService.createProxyRelationship(validated);
364:             res.status(201).json({ success: true, data: proxy });
365:         } catch (error) {
366:             handler.handleException(res, error);
367:         }
368:     }
369: );
370: ```
371: 
372: **What Makes This Good:**
373: - Zod validation
374: - Delegates to service
375: - Proper HTTP status codes
376: - Error handling
377: 
378: **Could Be Better:**
379: - Move validation to controller
380: - Use BaseController
381: 
382: ---
383: 
384: ## Anti-Patterns
385: 
386: ### Anti-Pattern 1: Business Logic in Routes (Bad ❌)
387: 
388: **File:** `/form/src/routes/responseRoutes.ts` (actual production code)
389: 
390: ```typescript
391: // ❌ ANTI-PATTERN: 200+ lines of business logic in route
392: router.post('/:formID/submit', async (req: Request, res: Response) => {
393:     try {
394:         const username = res.locals.claims.preferred_username;
395:         const responses = req.body.responses;
396:         const stepInstanceId = req.body.stepInstanceId;
397: 
398:         // ❌ Permission checking in route
399:         const userId = await userProfileService.getProfileByEmail(username).then(p => p.id);
400:         const canComplete = await permissionService.canCompleteStep(userId, stepInstanceId);
401:         if (!canComplete) {
402:             return res.status(403).json({ error: 'No permission' });
403:         }
404: 
405:         // ❌ Workflow logic in route
406:         const { createWorkflowEngine, CompleteStepCommand } = require('../workflow/core/WorkflowEngineV3');
407:         const engine = await createWorkflowEngine();
408:         const command = new CompleteStepCommand(
409:             stepInstanceId,
410:             userId,
411:             responses,
412:             additionalContext
413:         );
414:         const events = await engine.executeCommand(command);
415: 
416:         // ❌ Impersonation handling in route
417:         if (res.locals.isImpersonating) {
418:             impersonationContextStore.storeContext(stepInstanceId, {
419:                 originalUserId: res.locals.originalUserId,
420:                 effectiveUserId: userId,
421:             });
422:         }
423: 
424:         // ❌ Response processing in route
425:         const post = await PrismaService.main.post.findUnique({
426:             where: { id: postData.id },
427:             include: { comments: true },
428:         });
429: 
430:         // ❌ Permission check in route
431:         await checkPostPermissions(post, userId);
432: 
433:         // ... 100+ more lines of business logic
434: 
435:         res.json({ success: true, data: result });
436:     } catch (e) {
437:         handler.handleException(res, e);
438:     }
439: });
440: ```
441: 
442: **Why This Is Terrible:**
443: - 200+ lines of business logic
444: - Hard to test (requires HTTP mocking)
445: - Hard to reuse (tied to route)
446: - Mixed responsibilities
447: - Difficult to debug
448: - Performance tracking difficult
449: 
450: ### How to Refactor (Step-by-Step)
451: 
452: **Step 1: Create Controller**
453: 
454: ```typescript
455: // controllers/PostController.ts
456: export class PostController extends BaseController {
457:     private postService: PostService;
458: 
459:     constructor() {
460:         super();
461:         this.postService = new PostService();
462:     }
463: 
464:     async createPost(req: Request, res: Response): Promise<void> {
465:         try {
466:             const validated = createPostSchema.parse({
467:                 ...req.body,
468:             });
469: 
470:             const result = await this.postService.createPost(
471:                 validated,
472:                 res.locals.userId
473:             );
474: 
475:             this.handleSuccess(res, result, 'Post created successfully');
476:         } catch (error) {
477:             this.handleError(error, res, 'createPost');
478:         }
479:     }
480: }
481: ```
482: 
483: **Step 2: Create Service**
484: 
485: ```typescript
486: // services/postService.ts
487: export class PostService {
488:     async createPost(
489:         data: CreatePostDTO,
490:         userId: string
491:     ): Promise<PostResult> {
492:         // Permission check
493:         const canCreate = await permissionService.canCreatePost(userId);
494:         if (!canCreate) {
495:             throw new ForbiddenError('No permission to create post');
496:         }
497: 
498:         // Execute workflow
499:         const engine = await createWorkflowEngine();
500:         const command = new CompleteStepCommand(/* ... */);
501:         const events = await engine.executeCommand(command);
502: 
503:         // Handle impersonation if needed
504:         if (context.isImpersonating) {
505:             await this.handleImpersonation(data.stepInstanceId, context);
506:         }
507: 
508:         // Synchronize roles
509:         await this.synchronizeRoles(events, userId);
510: 
511:         return { events, success: true };
512:     }
513: 
514:     private async handleImpersonation(stepInstanceId: number, context: any) {
515:         impersonationContextStore.storeContext(stepInstanceId, {
516:             originalUserId: context.originalUserId,
517:             effectiveUserId: context.effectiveUserId,
518:         });
519:     }
520: 
521:     private async synchronizeRoles(events: WorkflowEvent[], userId: string) {
522:         // Role synchronization logic
523:     }
524: }
525: ```
526: 
527: **Step 3: Update Route**
528: 
529: ```typescript
530: // routes/postRoutes.ts
531: import { PostController } from '../controllers/PostController';
532: 
533: const router = Router();
534: const controller = new PostController();
535: 
536: // ✅ CLEAN: Just routing
537: router.post('/',
538:     SSOMiddlewareClient.verifyLoginStatus,
539:     auditMiddleware,
540:     async (req, res) => controller.createPost(req, res)
541: );
542: ```
543: 
544: **Result:**
545: - Route: 8 lines (was 200+)
546: - Controller: 25 lines (request handling)
547: - Service: 50 lines (business logic)
548: - Testable, reusable, maintainable!
549: 
550: ---
551: 
552: ## Error Handling
553: 
554: ### Controller Error Handling
555: 
556: ```typescript
557: async createUser(req: Request, res: Response): Promise<void> {
558:     try {
559:         const result = await this.userService.create(req.body);
560:         this.handleSuccess(res, result, 'User created', 201);
561:     } catch (error) {
562:         // BaseController.handleError automatically:
563:         // - Captures to Sentry with context
564:         // - Sets appropriate status code
565:         // - Returns formatted error response
566:         this.handleError(error, res, 'createUser');
567:     }
568: }
569: ```
570: 
571: ### Custom Error Status Codes
572: 
573: ```typescript
574: async getUser(req: Request, res: Response): Promise<void> {
575:     try {
576:         const user = await this.userService.findById(req.params.id);
577: 
578:         if (!user) {
579:             // Custom 404 status
580:             return this.handleError(
581:                 new Error('User not found'),
582:                 res,
583:                 'getUser',
584:                 404  // Custom status code
585:             );
586:         }
587: 
588:         this.handleSuccess(res, user);
589:     } catch (error) {
590:         this.handleError(error, res, 'getUser');
591:     }
592: }
593: ```
594: 
595: ### Validation Errors
596: 
597: ```typescript
598: async createUser(req: Request, res: Response): Promise<void> {
599:     try {
600:         const validated = createUserSchema.parse(req.body);
601:         const user = await this.userService.create(validated);
602:         this.handleSuccess(res, user, 'User created', 201);
603:     } catch (error) {
604:         // Zod errors get 400 status
605:         if (error instanceof z.ZodError) {
606:             return this.handleError(error, res, 'createUser', 400);
607:         }
608:         this.handleError(error, res, 'createUser');
609:     }
610: }
611: ```
612: 
613: ---
614: 
615: ## HTTP Status Codes
616: 
617: ### Standard Codes
618: 
619: | Code | Use Case | Example |
620: |------|----------|---------|
621: | 200 | Success (GET, PUT) | User retrieved, Updated |
622: | 201 | Created (POST) | User created |
623: | 204 | No Content (DELETE) | User deleted |
624: | 400 | Bad Request | Invalid input data |
625: | 401 | Unauthorized | Not authenticated |
626: | 403 | Forbidden | No permission |
627: | 404 | Not Found | Resource doesn't exist |
628: | 409 | Conflict | Duplicate resource |
629: | 422 | Unprocessable Entity | Validation failed |
630: | 500 | Internal Server Error | Unexpected error |
631: 
632: ### Usage Examples
633: 
634: ```typescript
635: // 200 - Success (default)
636: this.handleSuccess(res, user);
637: 
638: // 201 - Created
639: this.handleSuccess(res, user, 'Created', 201);
640: 
641: // 400 - Bad Request
642: this.handleError(error, res, 'operation', 400);
643: 
644: // 404 - Not Found
645: this.handleError(new Error('Not found'), res, 'operation', 404);
646: 
647: // 403 - Forbidden
648: this.handleError(new ForbiddenError('No permission'), res, 'operation', 403);
649: ```
650: 
651: ---
652: 
653: ## Refactoring Guide
654: 
655: ### Identify Routes Needing Refactoring
656: 
657: **Red Flags:**
658: - Route file > 100 lines
659: - Multiple try-catch blocks in one route
660: - Direct database access (Prisma calls)
661: - Complex business logic (if statements, loops)
662: - Permission checks in routes
663: 
664: **Check your routes:**
665: ```bash
666: # Find large route files
667: wc -l form/src/routes/*.ts | sort -n
668: 
669: # Find routes with Prisma usage
670: grep -r "PrismaService" form/src/routes/
671: ```
672: 
673: ### Refactoring Process
674: 
675: **1. Extract to Controller:**
676: ```typescript
677: // Before: Route with logic
678: router.post('/action', async (req, res) => {
679:     try {
680:         // 50 lines of logic
681:     } catch (e) {
682:         handler.handleException(res, e);
683:     }
684: });
685: 
686: // After: Clean route
687: router.post('/action', (req, res) => controller.performAction(req, res));
688: 
689: // New controller method
690: async performAction(req: Request, res: Response): Promise<void> {
691:     try {
692:         const result = await this.service.performAction(req.body);
693:         this.handleSuccess(res, result);
694:     } catch (error) {
695:         this.handleError(error, res, 'performAction');
696:     }
697: }
698: ```
699: 
700: **2. Extract to Service:**
701: ```typescript
702: // Controller stays thin
703: async performAction(req: Request, res: Response): Promise<void> {
704:     try {
705:         const validated = actionSchema.parse(req.body);
706:         const result = await this.actionService.execute(validated);
707:         this.handleSuccess(res, result);
708:     } catch (error) {
709:         this.handleError(error, res, 'performAction');
710:     }
711: }
712: 
713: // Service contains business logic
714: export class ActionService {
715:     async execute(data: ActionDTO): Promise<Result> {
716:         // All business logic here
717:         // Permission checks
718:         // Database operations
719:         // Complex transformations
720:         return result;
721:     }
722: }
723: ```
724: 
725: **3. Add Repository (if needed):**
726: ```typescript
727: // Service calls repository
728: export class ActionService {
729:     constructor(private actionRepository: ActionRepository) {}
730: 
731:     async execute(data: ActionDTO): Promise<Result> {
732:         // Business logic
733:         const entity = await this.actionRepository.findById(data.id);
734:         // More logic
735:         return await this.actionRepository.update(data.id, changes);
736:     }
737: }
738: 
739: // Repository handles data access
740: export class ActionRepository {
741:     async findById(id: number): Promise<Entity | null> {
742:         return PrismaService.main.entity.findUnique({ where: { id } });
743:     }
744: 
745:     async update(id: number, data: Partial<Entity>): Promise<Entity> {
746:         return PrismaService.main.entity.update({ where: { id }, data });
747:     }
748: }
749: ```
750: 
751: ---
752: 
753: **Related Files:**
754: - SKILL.md - Main guide
755: - [services-and-repositories.md](services-and-repositories.md) - Service layer details
756: - [complete-examples.md](backend-complete-examples.md) - Full refactoring examples
````

## File: typescript/references/sentry-and-monitoring.md
````markdown
  1: # Sentry Integration and Monitoring
  2: 
  3: Complete guide to error tracking and performance monitoring with Sentry v8.
  4: 
  5: ## Table of Contents
  6: 
  7: - [Core Principles](#core-principles)
  8: - [Sentry Initialization](#sentry-initialization)
  9: - [Error Capture Patterns](#error-capture-patterns)
 10: - [Performance Monitoring](#performance-monitoring)
 11: - [Cron Job Monitoring](#cron-job-monitoring)
 12: - [Error Context Best Practices](#error-context-best-practices)
 13: - [Common Mistakes](#common-mistakes)
 14: 
 15: ---
 16: 
 17: ## Core Principles
 18: 
 19: **MANDATORY**: All errors MUST be captured to Sentry. No exceptions.
 20: 
 21: **ALL ERRORS MUST BE CAPTURED** - Use Sentry v8 with comprehensive error tracking across all services.
 22: 
 23: ---
 24: 
 25: ## Sentry Initialization
 26: 
 27: ### instrument.ts Pattern
 28: 
 29: **Location:** `src/instrument.ts` (MUST be first import in server.ts and all cron jobs)
 30: 
 31: **Template for Microservices:**
 32: 
 33: ```typescript
 34: import * as Sentry from '@sentry/node';
 35: import * as fs from 'fs';
 36: import * as path from 'path';
 37: import * as ini from 'ini';
 38: 
 39: const sentryConfigPath = path.join(__dirname, '../sentry.ini');
 40: const sentryConfig = ini.parse(fs.readFileSync(sentryConfigPath, 'utf-8'));
 41: 
 42: Sentry.init({
 43:     dsn: sentryConfig.sentry?.dsn,
 44:     environment: process.env.NODE_ENV || 'development',
 45:     tracesSampleRate: parseFloat(sentryConfig.sentry?.tracesSampleRate || '0.1'),
 46:     profilesSampleRate: parseFloat(sentryConfig.sentry?.profilesSampleRate || '0.1'),
 47: 
 48:     integrations: [
 49:         ...Sentry.getDefaultIntegrations({}),
 50:         Sentry.extraErrorDataIntegration({ depth: 5 }),
 51:         Sentry.localVariablesIntegration(),
 52:         Sentry.requestDataIntegration({
 53:             include: {
 54:                 cookies: false,
 55:                 data: true,
 56:                 headers: true,
 57:                 ip: true,
 58:                 query_string: true,
 59:                 url: true,
 60:                 user: { id: true, email: true, username: true },
 61:             },
 62:         }),
 63:         Sentry.consoleIntegration(),
 64:         Sentry.contextLinesIntegration(),
 65:         Sentry.prismaIntegration(),
 66:     ],
 67: 
 68:     beforeSend(event, hint) {
 69:         // Filter health checks
 70:         if (event.request?.url?.includes('/healthcheck')) {
 71:             return null;
 72:         }
 73: 
 74:         // Scrub sensitive headers
 75:         if (event.request?.headers) {
 76:             delete event.request.headers['authorization'];
 77:             delete event.request.headers['cookie'];
 78:         }
 79: 
 80:         // Mask emails for PII
 81:         if (event.user?.email) {
 82:             event.user.email = event.user.email.replace(/^(.{2}).*(@.*)$/, '$1***$2');
 83:         }
 84: 
 85:         return event;
 86:     },
 87: 
 88:     ignoreErrors: [
 89:         /^Invalid JWT/,
 90:         /^JWT expired/,
 91:         'NetworkError',
 92:     ],
 93: });
 94: 
 95: // Set service context
 96: Sentry.setTags({
 97:     service: 'form',
 98:     version: '1.0.1',
 99: });
100: 
101: Sentry.setContext('runtime', {
102:     node_version: process.version,
103:     platform: process.platform,
104: });
105: ```
106: 
107: **Critical Points:**
108: - PII protection built-in (beforeSend)
109: - Filter non-critical errors
110: - Comprehensive integrations
111: - Prisma instrumentation
112: - Service-specific tagging
113: 
114: ---
115: 
116: ## Error Capture Patterns
117: 
118: ### 1. BaseController Pattern
119: 
120: ```typescript
121: // Use BaseController.handleError
122: protected handleError(error: unknown, res: Response, context: string, statusCode = 500): void {
123:     Sentry.withScope((scope) => {
124:         scope.setTag('controller', this.constructor.name);
125:         scope.setTag('operation', context);
126:         scope.setUser({ id: res.locals?.claims?.userId });
127:         Sentry.captureException(error);
128:     });
129: 
130:     res.status(statusCode).json({
131:         success: false,
132:         error: { message: error instanceof Error ? error.message : 'Error occurred' }
133:     });
134: }
135: ```
136: 
137: ### 2. Workflow Error Handling
138: 
139: ```typescript
140: import { SentryHelper } from '../utils/sentryHelper';
141: 
142: try {
143:     await businessOperation();
144: } catch (error) {
145:     SentryHelper.captureOperationError(error, {
146:         operationType: 'POST_CREATION',
147:         entityId: 123,
148:         userId: 'user-123',
149:         operation: 'createPost',
150:     });
151:     throw error;
152: }
153: ```
154: 
155: ### 3. Service Layer Error Handling
156: 
157: ```typescript
158: try {
159:     await someOperation();
160: } catch (error) {
161:     Sentry.captureException(error, {
162:         tags: {
163:             service: 'form',
164:             operation: 'someOperation'
165:         },
166:         extra: {
167:             userId: currentUser.id,
168:             entityId: 123
169:         }
170:     });
171:     throw error;
172: }
173: ```
174: 
175: ---
176: 
177: ## Performance Monitoring
178: 
179: ### Database Performance Tracking
180: 
181: ```typescript
182: import { DatabasePerformanceMonitor } from '../utils/databasePerformance';
183: 
184: const result = await DatabasePerformanceMonitor.withPerformanceTracking(
185:     'findMany',
186:     'UserProfile',
187:     async () => {
188:         return await PrismaService.main.userProfile.findMany({ take: 5 });
189:     }
190: );
191: ```
192: 
193: ### API Endpoint Spans
194: 
195: ```typescript
196: router.post('/operation', async (req, res) => {
197:     return await Sentry.startSpan({
198:         name: 'operation.execute',
199:         op: 'http.server',
200:         attributes: {
201:             'http.method': 'POST',
202:             'http.route': '/operation'
203:         }
204:     }, async () => {
205:         const result = await performOperation();
206:         res.json(result);
207:     });
208: });
209: ```
210: 
211: ---
212: 
213: ## Cron Job Monitoring
214: 
215: ### Mandatory Pattern
216: 
217: ```typescript
218: #!/usr/bin/env node
219: import '../instrument'; // FIRST LINE after shebang
220: import * as Sentry from '@sentry/node';
221: 
222: async function main() {
223:     return await Sentry.startSpan({
224:         name: 'cron.job-name',
225:         op: 'cron',
226:         attributes: {
227:             'cron.job': 'job-name',
228:             'cron.startTime': new Date().toISOString(),
229:         }
230:     }, async () => {
231:         try {
232:             // Cron job logic here
233:         } catch (error) {
234:             Sentry.captureException(error, {
235:                 tags: {
236:                     'cron.job': 'job-name',
237:                     'error.type': 'execution_error'
238:                 }
239:             });
240:             console.error('[Cron] Error:', error);
241:             process.exit(1);
242:         }
243:     });
244: }
245: 
246: main().then(() => {
247:     console.log('[Cron] Completed successfully');
248:     process.exit(0);
249: }).catch((error) => {
250:     console.error('[Cron] Fatal error:', error);
251:     process.exit(1);
252: });
253: ```
254: 
255: ---
256: 
257: ## Error Context Best Practices
258: 
259: ### Rich Context Example
260: 
261: ```typescript
262: Sentry.withScope((scope) => {
263:     // User context
264:     scope.setUser({
265:         id: user.id,
266:         email: user.email,
267:         username: user.username
268:     });
269: 
270:     // Tags for filtering
271:     scope.setTag('service', 'form');
272:     scope.setTag('endpoint', req.path);
273:     scope.setTag('method', req.method);
274: 
275:     // Structured context
276:     scope.setContext('operation', {
277:         type: 'workflow.complete',
278:         workflowId: 123,
279:         stepId: 456
280:     });
281: 
282:     // Breadcrumbs for timeline
283:     scope.addBreadcrumb({
284:         category: 'workflow',
285:         message: 'Starting step completion',
286:         level: 'info',
287:         data: { stepId: 456 }
288:     });
289: 
290:     Sentry.captureException(error);
291: });
292: ```
293: 
294: ---
295: 
296: ## Common Mistakes
297: 
298: ```typescript
299: // ❌ Swallowing errors
300: try {
301:     await riskyOperation();
302: } catch (error) {
303:     // Silent failure
304: }
305: 
306: // ❌ Generic error messages
307: throw new Error('Error occurred');
308: 
309: // ❌ Exposing sensitive data
310: Sentry.captureException(error, {
311:     extra: { password: user.password } // NEVER
312: });
313: 
314: // ❌ Missing async error handling
315: async function bad() {
316:     fetchData().then(data => processResult(data)); // Unhandled
317: }
318: 
319: // ✅ Proper async handling
320: async function good() {
321:     try {
322:         const data = await fetchData();
323:         processResult(data);
324:     } catch (error) {
325:         Sentry.captureException(error);
326:         throw error;
327:     }
328: }
329: ```
330: 
331: ---
332: 
333: **Related Files:**
334: - SKILL.md
335: - [routing-and-controllers.md](routing-and-controllers.md)
336: - [async-and-errors.md](async-and-errors.md)
````

## File: typescript/references/services-and-repositories.md
````markdown
  1: # Services and Repositories - Business Logic Layer
  2: 
  3: Complete guide to organizing business logic with services and data access with repositories.
  4: 
  5: ## Table of Contents
  6: 
  7: - [Service Layer Overview](#service-layer-overview)
  8: - [Dependency Injection Pattern](#dependency-injection-pattern)
  9: - [Singleton Pattern](#singleton-pattern)
 10: - [Repository Pattern](#repository-pattern)
 11: - [Service Design Principles](#service-design-principles)
 12: - [Caching Strategies](#caching-strategies)
 13: - [Testing Services](#testing-services)
 14: 
 15: ---
 16: 
 17: ## Service Layer Overview
 18: 
 19: ### Purpose of Services
 20: 
 21: **Services contain business logic** - the 'what' and 'why' of your application:
 22: 
 23: ```
 24: Controller asks: "Should I do this?"
 25: Service answers: "Yes/No, here's why, and here's what happens"
 26: Repository executes: "Here's the data you requested"
 27: ```
 28: 
 29: **Services are responsible for:**
 30: - ✅ Business rules enforcement
 31: - ✅ Orchestrating multiple repositories
 32: - ✅ Transaction management
 33: - ✅ Complex calculations
 34: - ✅ External service integration
 35: - ✅ Business validations
 36: 
 37: **Services should NOT:**
 38: - ❌ Know about HTTP (Request/Response)
 39: - ❌ Direct Prisma access (use repositories)
 40: - ❌ Handle route-specific logic
 41: - ❌ Format HTTP responses
 42: 
 43: ---
 44: 
 45: ## Dependency Injection Pattern
 46: 
 47: ### Why Dependency Injection?
 48: 
 49: **Benefits:**
 50: - Easy to test (inject mocks)
 51: - Clear dependencies
 52: - Flexible configuration
 53: - Promotes loose coupling
 54: 
 55: ### Excellent Example: NotificationService
 56: 
 57: **File:** `/blog-api/src/services/NotificationService.ts`
 58: 
 59: ```typescript
 60: // Define dependencies interface for clarity
 61: export interface NotificationServiceDependencies {
 62:     prisma: PrismaClient;
 63:     batchingService: BatchingService;
 64:     emailComposer: EmailComposer;
 65: }
 66: 
 67: // Service with dependency injection
 68: export class NotificationService {
 69:     private prisma: PrismaClient;
 70:     private batchingService: BatchingService;
 71:     private emailComposer: EmailComposer;
 72:     private preferencesCache: Map<string, { preferences: UserPreference; timestamp: number }> = new Map();
 73:     private CACHE_TTL = (notificationConfig.preferenceCacheTTLMinutes || 5) * 60 * 1000;
 74: 
 75:     // Dependencies injected via constructor
 76:     constructor(dependencies: NotificationServiceDependencies) {
 77:         this.prisma = dependencies.prisma;
 78:         this.batchingService = dependencies.batchingService;
 79:         this.emailComposer = dependencies.emailComposer;
 80:     }
 81: 
 82:     /**
 83:      * Create a notification and route it appropriately
 84:      */
 85:     async createNotification(params: CreateNotificationParams) {
 86:         const { recipientID, type, title, message, link, context = {}, channel = 'both', priority = NotificationPriority.NORMAL } = params;
 87: 
 88:         try {
 89:             // Get template and render content
 90:             const template = getNotificationTemplate(type);
 91:             const rendered = renderNotificationContent(template, context);
 92: 
 93:             // Create in-app notification record
 94:             const notificationId = await createNotificationRecord({
 95:                 instanceId: parseInt(context.instanceId || '0', 10),
 96:                 template: type,
 97:                 recipientUserId: recipientID,
 98:                 channel: channel === 'email' ? 'email' : 'inApp',
 99:                 contextData: context,
100:                 title: finalTitle,
101:                 message: finalMessage,
102:                 link: finalLink,
103:             });
104: 
105:             // Route notification based on channel
106:             if (channel === 'email' || channel === 'both') {
107:                 await this.routeNotification({
108:                     notificationId,
109:                     userId: recipientID,
110:                     type,
111:                     priority,
112:                     title: finalTitle,
113:                     message: finalMessage,
114:                     link: finalLink,
115:                     context,
116:                 });
117:             }
118: 
119:             return notification;
120:         } catch (error) {
121:             ErrorLogger.log(error, {
122:                 context: {
123:                     '[NotificationService] createNotification': {
124:                         type: params.type,
125:                         recipientID: params.recipientID,
126:                     },
127:                 },
128:             });
129:             throw error;
130:         }
131:     }
132: 
133:     /**
134:      * Route notification based on user preferences
135:      */
136:     private async routeNotification(params: { notificationId: number; userId: string; type: string; priority: NotificationPriority; title: string; message: string; link?: string; context?: Record<string, any> }) {
137:         // Get user preferences with caching
138:         const preferences = await this.getUserPreferences(params.userId);
139: 
140:         // Check if we should batch or send immediately
141:         if (this.shouldBatchEmail(preferences, params.type, params.priority)) {
142:             await this.batchingService.queueNotificationForBatch({
143:                 notificationId: params.notificationId,
144:                 userId: params.userId,
145:                 userPreference: preferences,
146:                 priority: params.priority,
147:             });
148:         } else {
149:             // Send immediately via EmailComposer
150:             await this.sendImmediateEmail({
151:                 userId: params.userId,
152:                 title: params.title,
153:                 message: params.message,
154:                 link: params.link,
155:                 context: params.context,
156:                 type: params.type,
157:             });
158:         }
159:     }
160: 
161:     /**
162:      * Determine if email should be batched
163:      */
164:     shouldBatchEmail(preferences: UserPreference, notificationType: string, priority: NotificationPriority): boolean {
165:         // HIGH priority always immediate
166:         if (priority === NotificationPriority.HIGH) {
167:             return false;
168:         }
169: 
170:         // Check batch mode
171:         const batchMode = preferences.emailBatchMode || BatchMode.IMMEDIATE;
172:         return batchMode !== BatchMode.IMMEDIATE;
173:     }
174: 
175:     /**
176:      * Get user preferences with caching
177:      */
178:     async getUserPreferences(userId: string): Promise<UserPreference> {
179:         // Check cache first
180:         const cached = this.preferencesCache.get(userId);
181:         if (cached && Date.now() - cached.timestamp < this.CACHE_TTL) {
182:             return cached.preferences;
183:         }
184: 
185:         const preference = await this.prisma.userPreference.findUnique({
186:             where: { userID: userId },
187:         });
188: 
189:         const finalPreferences = preference || DEFAULT_PREFERENCES;
190: 
191:         // Update cache
192:         this.preferencesCache.set(userId, {
193:             preferences: finalPreferences,
194:             timestamp: Date.now(),
195:         });
196: 
197:         return finalPreferences;
198:     }
199: }
200: ```
201: 
202: **Usage in Controller:**
203: 
204: ```typescript
205: // Instantiate with dependencies
206: const notificationService = new NotificationService({
207:     prisma: PrismaService.main,
208:     batchingService: new BatchingService(PrismaService.main),
209:     emailComposer: new EmailComposer(),
210: });
211: 
212: // Use in controller
213: const notification = await notificationService.createNotification({
214:     recipientID: 'user-123',
215:     type: 'AFRLWorkflowNotification',
216:     context: { workflowName: 'AFRL Monthly Report' },
217: });
218: ```
219: 
220: **Key Takeaways:**
221: - Dependencies passed via constructor
222: - Clear interface defines required dependencies
223: - Easy to test (inject mocks)
224: - Encapsulated caching logic
225: - Business rules isolated from HTTP
226: 
227: ---
228: 
229: ## Singleton Pattern
230: 
231: ### When to Use Singletons
232: 
233: **Use for:**
234: - Services with expensive initialization
235: - Services with shared state (caching)
236: - Services accessed from many places
237: - Permission services
238: - Configuration services
239: 
240: ### Example: PermissionService (Singleton)
241: 
242: **File:** `/blog-api/src/services/permissionService.ts`
243: 
244: ```typescript
245: import { PrismaClient } from '@prisma/client';
246: 
247: class PermissionService {
248:     private static instance: PermissionService;
249:     private prisma: PrismaClient;
250:     private permissionCache: Map<string, { canAccess: boolean; timestamp: number }> = new Map();
251:     private CACHE_TTL = 5 * 60 * 1000; // 5 minutes
252: 
253:     // Private constructor prevents direct instantiation
254:     private constructor() {
255:         this.prisma = PrismaService.main;
256:     }
257: 
258:     // Get singleton instance
259:     public static getInstance(): PermissionService {
260:         if (!PermissionService.instance) {
261:             PermissionService.instance = new PermissionService();
262:         }
263:         return PermissionService.instance;
264:     }
265: 
266:     /**
267:      * Check if user can complete a workflow step
268:      */
269:     async canCompleteStep(userId: string, stepInstanceId: number): Promise<boolean> {
270:         const cacheKey = `${userId}:${stepInstanceId}`;
271: 
272:         // Check cache
273:         const cached = this.permissionCache.get(cacheKey);
274:         if (cached && Date.now() - cached.timestamp < this.CACHE_TTL) {
275:             return cached.canAccess;
276:         }
277: 
278:         try {
279:             const post = await this.prisma.post.findUnique({
280:                 where: { id: postId },
281:                 include: {
282:                     author: true,
283:                     comments: {
284:                         include: {
285:                             user: true,
286:                         },
287:                     },
288:                 },
289:             });
290: 
291:             if (!post) {
292:                 return false;
293:             }
294: 
295:             // Check if user has permission
296:             const canEdit = post.authorId === userId ||
297:                 await this.isUserAdmin(userId);
298: 
299:             // Cache result
300:             this.permissionCache.set(cacheKey, {
301:                 canAccess: isAssigned,
302:                 timestamp: Date.now(),
303:             });
304: 
305:             return isAssigned;
306:         } catch (error) {
307:             console.error('[PermissionService] Error checking step permission:', error);
308:             return false;
309:         }
310:     }
311: 
312:     /**
313:      * Clear cache for user
314:      */
315:     clearUserCache(userId: string): void {
316:         for (const [key] of this.permissionCache) {
317:             if (key.startsWith(`${userId}:`)) {
318:                 this.permissionCache.delete(key);
319:             }
320:         }
321:     }
322: 
323:     /**
324:      * Clear all cache
325:      */
326:     clearCache(): void {
327:         this.permissionCache.clear();
328:     }
329: }
330: 
331: // Export singleton instance
332: export const permissionService = PermissionService.getInstance();
333: ```
334: 
335: **Usage:**
336: 
337: ```typescript
338: import { permissionService } from '../services/permissionService';
339: 
340: // Use anywhere in the codebase
341: const canComplete = await permissionService.canCompleteStep(userId, stepId);
342: 
343: if (!canComplete) {
344:     throw new ForbiddenError('You do not have permission to complete this step');
345: }
346: ```
347: 
348: ---
349: 
350: ## Repository Pattern
351: 
352: ### Purpose of Repositories
353: 
354: **Repositories abstract data access** - the 'how' of data operations:
355: 
356: ```
357: Service: "Get me all active users sorted by name"
358: Repository: "Here's the Prisma query that does that"
359: ```
360: 
361: **Repositories are responsible for:**
362: - ✅ All Prisma operations
363: - ✅ Query construction
364: - ✅ Query optimization (select, include)
365: - ✅ Database error handling
366: - ✅ Caching database results
367: 
368: **Repositories should NOT:**
369: - ❌ Contain business logic
370: - ❌ Know about HTTP
371: - ❌ Make decisions (that's service layer)
372: 
373: ### Repository Template
374: 
375: ```typescript
376: // repositories/UserRepository.ts
377: import { PrismaService } from '@project-lifecycle-portal/database';
378: import type { User, Prisma } from '@project-lifecycle-portal/database';
379: 
380: export class UserRepository {
381:     /**
382:      * Find user by ID with optimized query
383:      */
384:     async findById(userId: string): Promise<User | null> {
385:         try {
386:             return await PrismaService.main.user.findUnique({
387:                 where: { userID: userId },
388:                 select: {
389:                     userID: true,
390:                     email: true,
391:                     name: true,
392:                     isActive: true,
393:                     roles: true,
394:                     createdAt: true,
395:                     updatedAt: true,
396:                 },
397:             });
398:         } catch (error) {
399:             console.error('[UserRepository] Error finding user by ID:', error);
400:             throw new Error(`Failed to find user: ${userId}`);
401:         }
402:     }
403: 
404:     /**
405:      * Find all active users
406:      */
407:     async findActive(options?: { orderBy?: Prisma.UserOrderByWithRelationInput }): Promise<User[]> {
408:         try {
409:             return await PrismaService.main.user.findMany({
410:                 where: { isActive: true },
411:                 orderBy: options?.orderBy || { name: 'asc' },
412:                 select: {
413:                     userID: true,
414:                     email: true,
415:                     name: true,
416:                     roles: true,
417:                 },
418:             });
419:         } catch (error) {
420:             console.error('[UserRepository] Error finding active users:', error);
421:             throw new Error('Failed to find active users');
422:         }
423:     }
424: 
425:     /**
426:      * Find user by email
427:      */
428:     async findByEmail(email: string): Promise<User | null> {
429:         try {
430:             return await PrismaService.main.user.findUnique({
431:                 where: { email },
432:             });
433:         } catch (error) {
434:             console.error('[UserRepository] Error finding user by email:', error);
435:             throw new Error(`Failed to find user with email: ${email}`);
436:         }
437:     }
438: 
439:     /**
440:      * Create new user
441:      */
442:     async create(data: Prisma.UserCreateInput): Promise<User> {
443:         try {
444:             return await PrismaService.main.user.create({ data });
445:         } catch (error) {
446:             console.error('[UserRepository] Error creating user:', error);
447:             throw new Error('Failed to create user');
448:         }
449:     }
450: 
451:     /**
452:      * Update user
453:      */
454:     async update(userId: string, data: Prisma.UserUpdateInput): Promise<User> {
455:         try {
456:             return await PrismaService.main.user.update({
457:                 where: { userID: userId },
458:                 data,
459:             });
460:         } catch (error) {
461:             console.error('[UserRepository] Error updating user:', error);
462:             throw new Error(`Failed to update user: ${userId}`);
463:         }
464:     }
465: 
466:     /**
467:      * Delete user (soft delete by setting isActive = false)
468:      */
469:     async delete(userId: string): Promise<User> {
470:         try {
471:             return await PrismaService.main.user.update({
472:                 where: { userID: userId },
473:                 data: { isActive: false },
474:             });
475:         } catch (error) {
476:             console.error('[UserRepository] Error deleting user:', error);
477:             throw new Error(`Failed to delete user: ${userId}`);
478:         }
479:     }
480: 
481:     /**
482:      * Check if email exists
483:      */
484:     async emailExists(email: string): Promise<boolean> {
485:         try {
486:             const count = await PrismaService.main.user.count({
487:                 where: { email },
488:             });
489:             return count > 0;
490:         } catch (error) {
491:             console.error('[UserRepository] Error checking email exists:', error);
492:             throw new Error('Failed to check if email exists');
493:         }
494:     }
495: }
496: 
497: // Export singleton instance
498: export const userRepository = new UserRepository();
499: ```
500: 
501: **Using Repository in Service:**
502: 
503: ```typescript
504: // services/userService.ts
505: import { userRepository } from '../repositories/UserRepository';
506: import { ConflictError, NotFoundError } from '../utils/errors';
507: 
508: export class UserService {
509:     /**
510:      * Create new user with business rules
511:      */
512:     async createUser(data: { email: string; name: string; roles: string[] }): Promise<User> {
513:         // Business rule: Check if email already exists
514:         const emailExists = await userRepository.emailExists(data.email);
515:         if (emailExists) {
516:             throw new ConflictError('Email already exists');
517:         }
518: 
519:         // Business rule: Validate roles
520:         const validRoles = ['admin', 'operations', 'user'];
521:         const invalidRoles = data.roles.filter((role) => !validRoles.includes(role));
522:         if (invalidRoles.length > 0) {
523:             throw new ValidationError(`Invalid roles: ${invalidRoles.join(', ')}`);
524:         }
525: 
526:         // Create user via repository
527:         return await userRepository.create({
528:             email: data.email,
529:             name: data.name,
530:             roles: data.roles,
531:             isActive: true,
532:         });
533:     }
534: 
535:     /**
536:      * Get user by ID
537:      */
538:     async getUser(userId: string): Promise<User> {
539:         const user = await userRepository.findById(userId);
540: 
541:         if (!user) {
542:             throw new NotFoundError(`User not found: ${userId}`);
543:         }
544: 
545:         return user;
546:     }
547: }
548: ```
549: 
550: ---
551: 
552: ## Service Design Principles
553: 
554: ### 1. Single Responsibility
555: 
556: Each service should have ONE clear purpose:
557: 
558: ```typescript
559: // ✅ GOOD - Single responsibility
560: class UserService {
561:     async createUser() {}
562:     async updateUser() {}
563:     async deleteUser() {}
564: }
565: 
566: class EmailService {
567:     async sendEmail() {}
568:     async sendBulkEmails() {}
569: }
570: 
571: // ❌ BAD - Too many responsibilities
572: class UserService {
573:     async createUser() {}
574:     async sendWelcomeEmail() {}  // Should be EmailService
575:     async logUserActivity() {}   // Should be AuditService
576:     async processPayment() {}    // Should be PaymentService
577: }
578: ```
579: 
580: ### 2. Clear Method Names
581: 
582: Method names should describe WHAT they do:
583: 
584: ```typescript
585: // ✅ GOOD - Clear intent
586: async createNotification()
587: async getUserPreferences()
588: async shouldBatchEmail()
589: async routeNotification()
590: 
591: // ❌ BAD - Vague or misleading
592: async process()
593: async handle()
594: async doIt()
595: async execute()
596: ```
597: 
598: ### 3. Return Types
599: 
600: Always use explicit return types:
601: 
602: ```typescript
603: // ✅ GOOD - Explicit types
604: async createUser(data: CreateUserDTO): Promise<User> {}
605: async findUsers(): Promise<User[]> {}
606: async deleteUser(id: string): Promise<void> {}
607: 
608: // ❌ BAD - Implicit any
609: async createUser(data) {}  // No types!
610: ```
611: 
612: ### 4. Error Handling
613: 
614: Services should throw meaningful errors:
615: 
616: ```typescript
617: // ✅ GOOD - Meaningful errors
618: if (!user) {
619:     throw new NotFoundError(`User not found: ${userId}`);
620: }
621: 
622: if (emailExists) {
623:     throw new ConflictError('Email already exists');
624: }
625: 
626: // ❌ BAD - Generic errors
627: if (!user) {
628:     throw new Error('Error');  // What error?
629: }
630: ```
631: 
632: ### 5. Avoid God Services
633: 
634: Don't create services that do everything:
635: 
636: ```typescript
637: // ❌ BAD - God service
638: class WorkflowService {
639:     async startWorkflow() {}
640:     async completeStep() {}
641:     async assignRoles() {}
642:     async sendNotifications() {}  // Should be NotificationService
643:     async validatePermissions() {}  // Should be PermissionService
644:     async logAuditTrail() {}  // Should be AuditService
645:     // ... 50 more methods
646: }
647: 
648: // ✅ GOOD - Focused services
649: class WorkflowService {
650:     constructor(
651:         private notificationService: NotificationService,
652:         private permissionService: PermissionService,
653:         private auditService: AuditService
654:     ) {}
655: 
656:     async startWorkflow() {
657:         // Orchestrate other services
658:         await this.permissionService.checkPermission();
659:         await this.workflowRepository.create();
660:         await this.notificationService.notify();
661:         await this.auditService.log();
662:     }
663: }
664: ```
665: 
666: ---
667: 
668: ## Caching Strategies
669: 
670: ### 1. In-Memory Caching
671: 
672: ```typescript
673: class UserService {
674:     private cache: Map<string, { user: User; timestamp: number }> = new Map();
675:     private CACHE_TTL = 5 * 60 * 1000; // 5 minutes
676: 
677:     async getUser(userId: string): Promise<User> {
678:         // Check cache
679:         const cached = this.cache.get(userId);
680:         if (cached && Date.now() - cached.timestamp < this.CACHE_TTL) {
681:             return cached.user;
682:         }
683: 
684:         // Fetch from database
685:         const user = await userRepository.findById(userId);
686: 
687:         // Update cache
688:         if (user) {
689:             this.cache.set(userId, { user, timestamp: Date.now() });
690:         }
691: 
692:         return user;
693:     }
694: 
695:     clearUserCache(userId: string): void {
696:         this.cache.delete(userId);
697:     }
698: }
699: ```
700: 
701: ### 2. Cache Invalidation
702: 
703: ```typescript
704: class UserService {
705:     async updateUser(userId: string, data: UpdateUserDTO): Promise<User> {
706:         // Update in database
707:         const user = await userRepository.update(userId, data);
708: 
709:         // Invalidate cache
710:         this.clearUserCache(userId);
711: 
712:         return user;
713:     }
714: }
715: ```
716: 
717: ---
718: 
719: ## Testing Services
720: 
721: ### Unit Tests
722: 
723: ```typescript
724: // tests/userService.test.ts
725: import { UserService } from '../services/userService';
726: import { userRepository } from '../repositories/UserRepository';
727: import { ConflictError } from '../utils/errors';
728: 
729: // Mock repository
730: jest.mock('../repositories/UserRepository');
731: 
732: describe('UserService', () => {
733:     let userService: UserService;
734: 
735:     beforeEach(() => {
736:         userService = new UserService();
737:         jest.clearAllMocks();
738:     });
739: 
740:     describe('createUser', () => {
741:         it('should create user when email does not exist', async () => {
742:             // Arrange
743:             const userData = {
744:                 email: 'test@example.com',
745:                 name: 'Test User',
746:                 roles: ['user'],
747:             };
748: 
749:             (userRepository.emailExists as jest.Mock).mockResolvedValue(false);
750:             (userRepository.create as jest.Mock).mockResolvedValue({
751:                 userID: '123',
752:                 ...userData,
753:             });
754: 
755:             // Act
756:             const user = await userService.createUser(userData);
757: 
758:             // Assert
759:             expect(user).toBeDefined();
760:             expect(user.email).toBe(userData.email);
761:             expect(userRepository.emailExists).toHaveBeenCalledWith(userData.email);
762:             expect(userRepository.create).toHaveBeenCalled();
763:         });
764: 
765:         it('should throw ConflictError when email exists', async () => {
766:             // Arrange
767:             const userData = {
768:                 email: 'existing@example.com',
769:                 name: 'Test User',
770:                 roles: ['user'],
771:             };
772: 
773:             (userRepository.emailExists as jest.Mock).mockResolvedValue(true);
774: 
775:             // Act & Assert
776:             await expect(userService.createUser(userData)).rejects.toThrow(ConflictError);
777:             expect(userRepository.create).not.toHaveBeenCalled();
778:         });
779:     });
780: });
781: ```
782: 
783: ---
784: 
785: **Related Files:**
786: - SKILL.md - Main guide
787: - [routing-and-controllers.md](routing-and-controllers.md) - Controllers that use services
788: - [database-patterns.md](database-patterns.md) - Prisma and repository patterns
789: - [complete-examples.md](backend-complete-examples.md) - Full service/repository examples
````

## File: typescript/references/typescript-adapter.md
````markdown
  1: ---
  2: adapter:
  3:   language: typescript
  4:   display_name: "TypeScript / JavaScript"
  5:   version: "1.0"
  6: 
  7:   detection:
  8:     files: [package.json, tsconfig.json]
  9:     content_patterns:
 10:       - file: "package.json"
 11:         pattern: '"(typescript|@types/node)"'
 12:     confidence: 0.90
 13: 
 14:   commands:
 15:     build: "{pkg_manager} run build"
 16:     test: "{pkg_manager} test"
 17:     lint: "{pkg_manager} run lint"
 18:     lint_arch: "{pkg_manager} run lint:arch"
 19:     format: "{pkg_manager} run format"
 20:     start: "{pkg_manager} start"
 21:     dev: "{pkg_manager} run dev"
 22: 
 23:   package_manager:
 24:     detection:
 25:       - lockfile: "pnpm-lock.yaml"
 26:         manager: "pnpm"
 27:       - lockfile: "yarn.lock"
 28:         manager: "yarn"
 29:       - lockfile: "bun.lockb"
 30:         manager: "bun"
 31:       - lockfile: "package-lock.json"
 32:         manager: "npm"
 33:     default: "npm"
 34:     install_command: "{manager} install"
 35: 
 36:   route_detection:
 37:     server_indicators:
 38:       - pattern: 'require\(["\x27]express["\x27]\)|from ["\x27]express["\x27]'
 39:         description: "Express.js web framework"
 40:         frameworks: ["express"]
 41:       - pattern: 'require\(["\x27]fastify["\x27]\)|from ["\x27]fastify["\x27]'
 42:         description: "Fastify web framework"
 43:         frameworks: ["fastify"]
 44:       - pattern: 'from ["\x27]@nestjs/common["\x27]'
 45:         description: "NestJS framework"
 46:         frameworks: ["nestjs"]
 47:       - pattern: 'require\(["\x27]koa["\x27]\)|from ["\x27]koa["\x27]'
 48:         description: "Koa web framework"
 49:         frameworks: ["koa"]
 50:       - pattern: 'require\(["\x27]hono["\x27]\)|from ["\x27]hono["\x27]'
 51:         description: "Hono web framework"
 52:         frameworks: ["hono"]
 53:       - pattern: 'createServer|http\.Server'
 54:         description: "Node.js HTTP server"
 55:         frameworks: ["http"]
 56: 
 57:     cli_indicators:
 58:       - pattern: 'require\(["\x27]commander["\x27]\)|from ["\x27]commander["\x27]'
 59:         description: "Commander.js CLI framework"
 60:         frameworks: ["commander"]
 61:       - pattern: 'require\(["\x27]yargs["\x27]\)|from ["\x27]yargs["\x27]'
 62:         description: "Yargs CLI framework"
 63:         frameworks: ["yargs"]
 64:       - pattern: 'require\(["\x27]@oclif/core["\x27]\)|from ["\x27]@oclif'
 65:         description: "Oclif CLI framework"
 66:         frameworks: ["oclif"]
 67:       - pattern: 'require\(["\x27]inquirer["\x27]\)|from ["\x27]inquirer["\x27]'
 68:         description: "Inquirer.js interactive CLI"
 69:         frameworks: ["inquirer"]
 70: 
 71:     frontend_indicators:
 72:       - pattern: 'from ["\x27]react["\x27]|require\(["\x27]react["\x27]\)'
 73:         description: "React"
 74:         frameworks: ["react"]
 75:       - pattern: 'from ["\x27]vue["\x27]|createApp'
 76:         description: "Vue.js"
 77:         frameworks: ["vue"]
 78:       - pattern: 'from ["\x27]svelte["\x27]'
 79:         description: "Svelte"
 80:         frameworks: ["svelte"]
 81:       - pattern: 'from ["\x27]next["\x27]|from ["\x27]next/'
 82:         description: "Next.js"
 83:         frameworks: ["next"]
 84:       - pattern: 'defineNuxtConfig|from ["\x27]nuxt["\x27]'
 85:         description: "Nuxt"
 86:         frameworks: ["nuxt"]
 87: 
 88:     patterns:
 89:       # Express / Koa style
 90:       - type: route
 91:         regex: '(app|router)\.(get|post|put|delete|patch|all)\s*\(\s*`"\x27`["\x27]'
 92:         groups: [_, method, path]
 93:         frameworks: ["express", "koa", "hono"]
 94:       # Fastify
 95:       - type: route
 96:         regex: '(fastify|server|app)\.(get|post|put|delete|patch)\s*\(\s*`"\x27`["\x27]'
 97:         groups: [_, method, path]
 98:         frameworks: ["fastify"]
 99:       # NestJS decorators
100:       - type: route
101:         regex: '@(Get|Post|Put|Delete|Patch)\s*\(\s*`"\x27`["\x27]?\s*\)'
102:         groups: [method, path]
103:         frameworks: ["nestjs"]
104:       # Next.js app router (file-based)
105:       - type: route
106:         regex: 'export\s+(?:async\s+)?function\s+(GET|POST|PUT|DELETE|PATCH)'
107:         groups: [method]
108:         frameworks: ["next"]
109:       # Commander CLI
110:       - type: command
111:         regex: '\.command\s*\(\s*`"\x27`["\x27]'
112:         groups: [command_name]
113:         frameworks: ["commander"]
114:       # Yargs
115:       - type: command
116:         regex: '\.command\s*\(\s*`"\x27`'
117:         groups: [command_name]
118:         frameworks: ["yargs"]
119: 
120:   import_analysis:
121:     list_packages: null  # TS doesn't have a native package lister
122:     import_pattern: "from `'\"`['\"]|require\\(`'\"`['\"]\\)"
123:     source_extensions: [".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs"]
124:     module_root_file: "package.json"
125: 
126:   layer_conventions:
127:     patterns:
128:       - layer: 0
129:         paths: ["src/types", "src/models", "types", "shared/types"]
130:         description: "Type definitions, interfaces, schemas"
131:       - layer: 1
132:         paths: ["src/utils", "src/lib", "src/helpers", "utils", "lib"]
133:         description: "Utility functions, depend only on types"
134:       - layer: 2
135:         paths: ["src/services", "src/core", "services", "core"]
136:         description: "Business logic layer"
137:       - layer: 3
138:         paths: ["src/controllers", "src/handlers", "src/routes", "src/api"]
139:         description: "HTTP/API handlers"
140:       - layer: 4
141:         paths: ["src/app", "src/pages", "src/index.ts", "src/main.ts"]
142:         description: "Application entry points"
143: 
144:   dependency_detection:
145:     manifest_file: "package.json"
146:     databases:
147:       - pattern: '"(pg|postgres|@prisma/client|typeorm|knex|drizzle-orm|sequelize)"'
148:         type: "postgres"
149:         default_port: 5432
150:       - pattern: '"(mysql2|mysql)"'
151:         type: "mysql"
152:         default_port: 3306
153:       - pattern: '"(mongodb|mongoose|mongosh)"'
154:         type: "mongodb"
155:         default_port: 27017
156:       - pattern: '"(redis|ioredis|@redis/client)"'
157:         type: "redis"
158:         default_port: 6379
159:       - pattern: '"(better-sqlite3|sql.js)"'
160:         type: "sqlite"
161:         default_port: 0
162:     services:
163:       - pattern: '"(kafkajs|@kafka-js/confluent-schema-registry)"'
164:         type: "kafka"
165:         default_port: 9092
166:       - pattern: '"(amqplib|amqp-connection-manager)"'
167:         type: "rabbitmq"
168:         default_port: 5672
169:       - pattern: '"(@elastic/elasticsearch)"'
170:         type: "elasticsearch"
171:         default_port: 9200
172:     env_var_patterns:
173:       - pattern: 'process\.env\.([A-Z_][A-Z0-9_]*)'
174:       - pattern: 'process\.env\`[\x27"`[\x27"]\]'
175: 
176:   linter:
177:     template_section: "typescript-linter"
178:     script_extension: ".ts"
179:     run_command: "npx ts-node scripts/lint-deps.ts"
180: 
181:   naming:
182:     file_pattern: "^[a-zA-Z][a-zA-Z0-9.-]*\\.(ts|tsx|js|jsx|mjs|cjs)$"
183:     test_pattern: "^[a-zA-Z][a-zA-Z0-9.-]*\\.(test|spec)\\.(ts|tsx|js|jsx)$"
184:     directory_style: "kebab-case"
185: 
186:   ci:
187:     github_actions:
188:       image: "node:20"
189:       setup_steps:
190:         - "uses: actions/setup-node@v4\n  with:\n    node-version: '20'"
191:       cache_paths: ["node_modules", ".next/cache"]
192: ---
193: 
194: # TypeScript / JavaScript Adapter
195: 
196: ## Package Manager Detection
197: 
198: TypeScript projects have multiple package managers. Detection priority:
199: 
200: | Lock File | Manager | Run Command |
201: |-----------|---------|-------------|
202: | `pnpm-lock.yaml` | pnpm | `pnpm run <script>` |
203: | `yarn.lock` | yarn | `yarn <script>` |
204: | `bun.lockb` | bun | `bun run <script>` |
205: | `package-lock.json` | npm | `npm run <script>` |
206: 
207: All `{pkg_manager}` placeholders in commands are resolved at detection time.
208: 
209: ## Server Start Command Inference
210: 
211: 1. Existing `harness/config/environment.json` startup command, if present
212: 2. `package.json` → `scripts.start` exists → `{pkg_manager} start`
213: 3. `package.json` → `scripts.dev` exists → `{pkg_manager} run dev`
214: 4. `dist/index.js` exists → `node dist/index.js`
215: 5. `src/index.ts` exists → `npx ts-node src/index.ts`
216: 
217: ## Port Detection
218: 
219: 1. Existing `harness/config/environment.json` readiness port, if present
220: 2. `package.json` scripts containing `PORT=(\d+)` → use that port
221: 3. `.env` containing `PORT=(\d+)` → use that port
222: 4. Default: 3000 (frontend), 8080 (server)
223: 
224: ## Framework-Specific Notes
225: 
226: ### Next.js / Nuxt
227: - File-based routing: routes are derived from `app/` or `pages/` directory structure
228: - API routes: `app/api/**/route.ts` (Next.js App Router)
229: - Use `next build && next start` for production verification
230: 
231: ### NestJS
232: - Decorator-based routing: `@Get()`, `@Post()`, `@Controller('prefix')`
233: - Module system: scan `*.module.ts` for service registration
234: - Default port: 3000
235: 
236: ### Express / Fastify
237: - Explicit routing: `app.get('/path', handler)`
238: - Middleware chain matters for verification order
239: 
240: ## Monorepo Support
241: 
242: If `workspaces` in `package.json` or `pnpm-workspace.yaml` exists:
243: - Run detection per-workspace
244: - Each workspace may have its own adapter overlay
245: - Build order respects workspace dependency graph
````

## File: typescript/references/typescript-standards.md
````markdown
  1: # TypeScript Standards
  2: 
  3: TypeScript best practices for type safety and maintainability in React frontend code.
  4: 
  5: ---
  6: 
  7: ## Strict Mode
  8: 
  9: ### Configuration
 10: 
 11: TypeScript strict mode is **enabled** in the project:
 12: 
 13: ```json
 14: // tsconfig.json
 15: {
 16:     "compilerOptions": {
 17:         "strict": true,
 18:         "noImplicitAny": true,
 19:         "strictNullChecks": true
 20:     }
 21: }
 22: ```
 23: 
 24: **This means:**
 25: - No implicit `any` types
 26: - Null/undefined must be handled explicitly
 27: - Type safety enforced
 28: 
 29: ---
 30: 
 31: ## No `any` Type
 32: 
 33: ### The Rule
 34: 
 35: ```typescript
 36: // ❌ NEVER use any
 37: function handleData(data: any) {
 38:     return data.something;
 39: }
 40: 
 41: // ✅ Use specific types
 42: interface MyData {
 43:     something: string;
 44: }
 45: 
 46: function handleData(data: MyData) {
 47:     return data.something;
 48: }
 49: 
 50: // ✅ Or use unknown for truly unknown data
 51: function handleUnknown(data: unknown) {
 52:     if (typeof data === 'object' && data !== null && 'something' in data) {
 53:         return (data as MyData).something;
 54:     }
 55: }
 56: ```
 57: 
 58: **If you truly don't know the type:**
 59: - Use `unknown` (forces type checking)
 60: - Use type guards to narrow
 61: - Document why type is unknown
 62: 
 63: ---
 64: 
 65: ## Explicit Return Types
 66: 
 67: ### Function Return Types
 68: 
 69: ```typescript
 70: // ✅ CORRECT - Explicit return type
 71: function getUser(id: number): Promise<User> {
 72:     return apiClient.get(`/users/${id}`);
 73: }
 74: 
 75: function calculateTotal(items: Item[]): number {
 76:     return items.reduce((sum, item) => sum + item.price, 0);
 77: }
 78: 
 79: // ❌ AVOID - Implicit return type (less clear)
 80: function getUser(id: number) {
 81:     return apiClient.get(`/users/${id}`);
 82: }
 83: ```
 84: 
 85: ### Component Return Types
 86: 
 87: ```typescript
 88: // React.FC already provides return type (ReactElement)
 89: export const MyComponent: React.FC<Props> = ({ prop }) => {
 90:     return <div>{prop}</div>;
 91: };
 92: 
 93: // For custom hooks
 94: function useMyData(id: number): { data: Data; isLoading: boolean } {
 95:     const [data, setData] = useState<Data | null>(null);
 96:     const [isLoading, setIsLoading] = useState(true);
 97: 
 98:     return { data: data!, isLoading };
 99: }
100: ```
101: 
102: ---
103: 
104: ## Type Imports
105: 
106: ### Use 'type' Keyword
107: 
108: ```typescript
109: // ✅ CORRECT - Explicitly mark as type import
110: import type { User } from '~types/user';
111: import type { Post } from '~types/post';
112: import type { SxProps, Theme } from '@mui/material';
113: 
114: // ❌ AVOID - Mixed value and type imports
115: import { User } from '~types/user';  // Unclear if type or value
116: ```
117: 
118: **Benefits:**
119: - Clearly separates types from values
120: - Better tree-shaking
121: - Prevents circular dependencies
122: - TypeScript compiler optimization
123: 
124: ---
125: 
126: ## Component Prop Interfaces
127: 
128: ### Interface Pattern
129: 
130: ```typescript
131: /**
132:  * Props for MyComponent
133:  */
134: interface MyComponentProps {
135:     /** The user ID to display */
136:     userId: number;
137: 
138:     /** Optional callback when action completes */
139:     onComplete?: () => void;
140: 
141:     /** Display mode for the component */
142:     mode?: 'view' | 'edit';
143: 
144:     /** Additional CSS classes */
145:     className?: string;
146: }
147: 
148: export const MyComponent: React.FC<MyComponentProps> = ({
149:     userId,
150:     onComplete,
151:     mode = 'view',  // Default value
152:     className,
153: }) => {
154:     return <div>...</div>;
155: };
156: ```
157: 
158: **Key Points:**
159: - Separate interface for props
160: - JSDoc comments for each prop
161: - Optional props use `?`
162: - Provide defaults in destructuring
163: 
164: ### Props with Children
165: 
166: ```typescript
167: interface ContainerProps {
168:     children: React.ReactNode;
169:     title: string;
170: }
171: 
172: // React.FC automatically includes children type, but be explicit
173: export const Container: React.FC<ContainerProps> = ({ children, title }) => {
174:     return (
175:         <div>
176:             <h2>{title}</h2>
177:             {children}
178:         </div>
179:     );
180: };
181: ```
182: 
183: ---
184: 
185: ## Utility Types
186: 
187: ### Partial<T>
188: 
189: ```typescript
190: // Make all properties optional
191: type UserUpdate = Partial<User>;
192: 
193: function updateUser(id: number, updates: Partial<User>) {
194:     // updates can have any subset of User properties
195: }
196: ```
197: 
198: ### Pick<T, K>
199: 
200: ```typescript
201: // Select specific properties
202: type UserPreview = Pick<User, 'id' | 'name' | 'email'>;
203: 
204: const preview: UserPreview = {
205:     id: 1,
206:     name: 'John',
207:     email: 'john@example.com',
208:     // Other User properties not allowed
209: };
210: ```
211: 
212: ### Omit<T, K>
213: 
214: ```typescript
215: // Exclude specific properties
216: type UserWithoutPassword = Omit<User, 'password' | 'passwordHash'>;
217: 
218: const publicUser: UserWithoutPassword = {
219:     id: 1,
220:     name: 'John',
221:     email: 'john@example.com',
222:     // password and passwordHash not allowed
223: };
224: ```
225: 
226: ### Required<T>
227: 
228: ```typescript
229: // Make all properties required
230: type RequiredConfig = Required<Config>;  // All optional props become required
231: ```
232: 
233: ### Record<K, V>
234: 
235: ```typescript
236: // Type-safe object/map
237: const userMap: Record<string, User> = {
238:     'user1': { id: 1, name: 'John' },
239:     'user2': { id: 2, name: 'Jane' },
240: };
241: 
242: // For styles
243: import type { SxProps, Theme } from '@mui/material';
244: 
245: const styles: Record<string, SxProps<Theme>> = {
246:     container: { p: 2 },
247:     header: { mb: 1 },
248: };
249: ```
250: 
251: ---
252: 
253: ## Type Guards
254: 
255: ### Basic Type Guards
256: 
257: ```typescript
258: function isUser(data: unknown): data is User {
259:     return (
260:         typeof data === 'object' &&
261:         data !== null &&
262:         'id' in data &&
263:         'name' in data
264:     );
265: }
266: 
267: // Usage
268: if (isUser(response)) {
269:     console.log(response.name);  // TypeScript knows it's User
270: }
271: ```
272: 
273: ### Discriminated Unions
274: 
275: ```typescript
276: type LoadingState =
277:     | { status: 'idle' }
278:     | { status: 'loading' }
279:     | { status: 'success'; data: Data }
280:     | { status: 'error'; error: Error };
281: 
282: function Component({ state }: { state: LoadingState }) {
283:     // TypeScript narrows type based on status
284:     if (state.status === 'success') {
285:         return <Display data={state.data} />;  // data available here
286:     }
287: 
288:     if (state.status === 'error') {
289:         return <Error error={state.error} />;  // error available here
290:     }
291: 
292:     return <Loading />;
293: }
294: ```
295: 
296: ---
297: 
298: ## Generic Types
299: 
300: ### Generic Functions
301: 
302: ```typescript
303: function getById<T>(items: T[], id: number): T | undefined {
304:     return items.find(item => (item as any).id === id);
305: }
306: 
307: // Usage with type inference
308: const users: User[] = [...];
309: const user = getById(users, 123);  // Type: User | undefined
310: ```
311: 
312: ### Generic Components
313: 
314: ```typescript
315: interface ListProps<T> {
316:     items: T[];
317:     renderItem: (item: T) => React.ReactNode;
318: }
319: 
320: export function List<T>({ items, renderItem }: ListProps<T>): React.ReactElement {
321:     return (
322:         <div>
323:             {items.map((item, index) => (
324:                 <div key={index}>{renderItem(item)}</div>
325:             ))}
326:         </div>
327:     );
328: }
329: 
330: // Usage
331: <List<User>
332:     items={users}
333:     renderItem={(user) => <UserCard user={user} />}
334: />
335: ```
336: 
337: ---
338: 
339: ## Type Assertions (Use Sparingly)
340: 
341: ### When to Use
342: 
343: ```typescript
344: // ✅ OK - When you know more than TypeScript
345: const element = document.getElementById('my-element') as HTMLInputElement;
346: const value = element.value;
347: 
348: // ✅ OK - API response that you've validated
349: const response = await api.getData();
350: const user = response.data as User;  // You know the shape
351: ```
352: 
353: ### When NOT to Use
354: 
355: ```typescript
356: // ❌ AVOID - Circumventing type safety
357: const data = getData() as any;  // WRONG - defeats TypeScript
358: 
359: // ❌ AVOID - Unsafe assertion
360: const value = unknownValue as string;  // Might not actually be string
361: ```
362: 
363: ---
364: 
365: ## Null/Undefined Handling
366: 
367: ### Optional Chaining
368: 
369: ```typescript
370: // ✅ CORRECT
371: const name = user?.profile?.name;
372: 
373: // Equivalent to:
374: const name = user && user.profile && user.profile.name;
375: ```
376: 
377: ### Nullish Coalescing
378: 
379: ```typescript
380: // ✅ CORRECT
381: const displayName = user?.name ?? 'Anonymous';
382: 
383: // Only uses default if null or undefined
384: // (Different from || which triggers on '', 0, false)
385: ```
386: 
387: ### Non-Null Assertion (Use Carefully)
388: 
389: ```typescript
390: // ✅ OK - When you're certain value exists
391: const data = queryClient.getQueryData<Data>(['data'])!;
392: 
393: // ⚠️ CAREFUL - Only use when you KNOW it's not null
394: // Better to check explicitly:
395: const data = queryClient.getQueryData<Data>(['data']);
396: if (data) {
397:     // Use data
398: }
399: ```
400: 
401: ---
402: 
403: ## Summary
404: 
405: **TypeScript Checklist:**
406: - ✅ Strict mode enabled
407: - ✅ No `any` type (use `unknown` if needed)
408: - ✅ Explicit return types on functions
409: - ✅ Use `import type` for type imports
410: - ✅ JSDoc comments on prop interfaces
411: - ✅ Utility types (Partial, Pick, Omit, Required, Record)
412: - ✅ Type guards for narrowing
413: - ✅ Optional chaining and nullish coalescing
414: - ❌ Avoid type assertions unless necessary
415: 
416: **See Also:**
417: - [component-patterns.md](component-patterns.md) - Component typing
418: - [data-fetching.md](data-fetching.md) - API typing
````

## File: typescript/references/validation-patterns.md
````markdown
  1: # Validation Patterns - Input Validation with Zod
  2: 
  3: Complete guide to input validation using Zod schemas for type-safe validation.
  4: 
  5: ## Table of Contents
  6: 
  7: - [Why Zod?](#why-zod)
  8: - [Basic Zod Patterns](#basic-zod-patterns)
  9: - [Schema Examples from Codebase](#schema-examples-from-codebase)
 10: - [Route-Level Validation](#route-level-validation)
 11: - [Controller Validation](#controller-validation)
 12: - [DTO Pattern](#dto-pattern)
 13: - [Error Handling](#error-handling)
 14: - [Advanced Patterns](#advanced-patterns)
 15: 
 16: ---
 17: 
 18: ## Why Zod?
 19: 
 20: ### Benefits Over Joi/Other Libraries
 21: 
 22: **Type Safety:**
 23: - ✅ Full TypeScript inference
 24: - ✅ Runtime + compile-time validation
 25: - ✅ Automatic type generation
 26: 
 27: **Developer Experience:**
 28: - ✅ Intuitive API
 29: - ✅ Composable schemas
 30: - ✅ Excellent error messages
 31: 
 32: **Performance:**
 33: - ✅ Fast validation
 34: - ✅ Small bundle size
 35: - ✅ Tree-shakeable
 36: 
 37: ### Migration from Joi
 38: 
 39: Modern validation uses Zod instead of Joi:
 40: 
 41: ```typescript
 42: // ❌ OLD - Joi (being phased out)
 43: const schema = Joi.object({
 44:     email: Joi.string().email().required(),
 45:     name: Joi.string().min(3).required(),
 46: });
 47: 
 48: // ✅ NEW - Zod (preferred)
 49: const schema = z.object({
 50:     email: z.string().email(),
 51:     name: z.string().min(3),
 52: });
 53: ```
 54: 
 55: ---
 56: 
 57: ## Basic Zod Patterns
 58: 
 59: ### Primitive Types
 60: 
 61: ```typescript
 62: import { z } from 'zod';
 63: 
 64: // Strings
 65: const nameSchema = z.string();
 66: const emailSchema = z.string().email();
 67: const urlSchema = z.string().url();
 68: const uuidSchema = z.string().uuid();
 69: const minLengthSchema = z.string().min(3);
 70: const maxLengthSchema = z.string().max(100);
 71: 
 72: // Numbers
 73: const ageSchema = z.number().int().positive();
 74: const priceSchema = z.number().positive();
 75: const rangeSchema = z.number().min(0).max(100);
 76: 
 77: // Booleans
 78: const activeSchema = z.boolean();
 79: 
 80: // Dates
 81: const dateSchema = z.string().datetime(); // ISO 8601 string
 82: const nativeDateSchema = z.date(); // Native Date object
 83: 
 84: // Enums
 85: const roleSchema = z.enum(['admin', 'operations', 'user']);
 86: const statusSchema = z.enum(['PENDING', 'APPROVED', 'REJECTED']);
 87: ```
 88: 
 89: ### Objects
 90: 
 91: ```typescript
 92: // Simple object
 93: const userSchema = z.object({
 94:     email: z.string().email(),
 95:     name: z.string(),
 96:     age: z.number().int().positive(),
 97: });
 98: 
 99: // Nested objects
100: const addressSchema = z.object({
101:     street: z.string(),
102:     city: z.string(),
103:     zipCode: z.string().regex(/^\d{5}$/),
104: });
105: 
106: const userWithAddressSchema = z.object({
107:     name: z.string(),
108:     address: addressSchema,
109: });
110: 
111: // Optional fields
112: const userSchema = z.object({
113:     name: z.string(),
114:     email: z.string().email().optional(),
115:     phone: z.string().optional(),
116: });
117: 
118: // Nullable fields
119: const userSchema = z.object({
120:     name: z.string(),
121:     middleName: z.string().nullable(),
122: });
123: ```
124: 
125: ### Arrays
126: 
127: ```typescript
128: // Array of primitives
129: const rolesSchema = z.array(z.string());
130: const numbersSchema = z.array(z.number());
131: 
132: // Array of objects
133: const usersSchema = z.array(
134:     z.object({
135:         id: z.string(),
136:         name: z.string(),
137:     })
138: );
139: 
140: // Array with constraints
141: const tagsSchema = z.array(z.string()).min(1).max(10);
142: const nonEmptyArray = z.array(z.string()).nonempty();
143: ```
144: 
145: ---
146: 
147: ## Schema Examples from Codebase
148: 
149: ### Form Validation Schemas
150: 
151: **File:** `/form/src/helpers/zodSchemas.ts`
152: 
153: ```typescript
154: import { z } from 'zod';
155: 
156: // Question types enum
157: export const questionTypeSchema = z.enum([
158:     'input',
159:     'textbox',
160:     'editor',
161:     'dropdown',
162:     'autocomplete',
163:     'checkbox',
164:     'radio',
165:     'upload',
166: ]);
167: 
168: // Upload types
169: export const uploadTypeSchema = z.array(
170:     z.enum(['pdf', 'image', 'excel', 'video', 'powerpoint', 'word']).nullable()
171: );
172: 
173: // Input types
174: export const inputTypeSchema = z
175:     .enum(['date', 'number', 'input', 'currency'])
176:     .nullable();
177: 
178: // Question option
179: export const questionOptionSchema = z.object({
180:     id: z.number().int().positive().optional(),
181:     controlTag: z.string().max(150).nullable().optional(),
182:     label: z.string().max(100).nullable().optional(),
183:     order: z.number().int().min(0).default(0),
184: });
185: 
186: // Question schema
187: export const questionSchema = z.object({
188:     id: z.number().int().positive().optional(),
189:     formID: z.number().int().positive(),
190:     sectionID: z.number().int().positive().optional(),
191:     options: z.array(questionOptionSchema).optional(),
192:     label: z.string().max(500),
193:     description: z.string().max(5000).optional(),
194:     type: questionTypeSchema,
195:     uploadTypes: uploadTypeSchema.optional(),
196:     inputType: inputTypeSchema.optional(),
197:     tags: z.array(z.string().max(150)).optional(),
198:     required: z.boolean(),
199:     isStandard: z.boolean().optional(),
200:     deprecatedKey: z.string().nullable().optional(),
201:     maxLength: z.number().int().positive().nullable().optional(),
202:     isOptionsSorted: z.boolean().optional(),
203: });
204: 
205: // Form section schema
206: export const formSectionSchema = z.object({
207:     id: z.number().int().positive(),
208:     formID: z.number().int().positive(),
209:     questions: z.array(questionSchema).optional(),
210:     label: z.string().max(500),
211:     description: z.string().max(5000).optional(),
212:     isStandard: z.boolean(),
213: });
214: 
215: // Create form schema
216: export const createFormSchema = z.object({
217:     id: z.number().int().positive(),
218:     label: z.string().max(150),
219:     description: z.string().max(6000).nullable().optional(),
220:     isPhase: z.boolean().optional(),
221:     username: z.string(),
222: });
223: 
224: // Update order schema
225: export const updateOrderSchema = z.object({
226:     source: z.object({
227:         index: z.number().int().min(0),
228:         sectionID: z.number().int().min(0),
229:     }),
230:     destination: z.object({
231:         index: z.number().int().min(0),
232:         sectionID: z.number().int().min(0),
233:     }),
234: });
235: 
236: // Controller-specific validation schemas
237: export const createQuestionValidationSchema = z.object({
238:     formID: z.number().int().positive(),
239:     sectionID: z.number().int().positive(),
240:     question: questionSchema,
241:     index: z.number().int().min(0).nullable().optional(),
242:     username: z.string(),
243: });
244: 
245: export const updateQuestionValidationSchema = z.object({
246:     questionID: z.number().int().positive(),
247:     username: z.string(),
248:     question: questionSchema,
249: });
250: ```
251: 
252: ### Proxy Relationship Schema
253: 
254: ```typescript
255: // Proxy relationship validation
256: const createProxySchema = z.object({
257:     originalUserID: z.string().min(1),
258:     proxyUserID: z.string().min(1),
259:     startsAt: z.string().datetime(),
260:     expiresAt: z.string().datetime(),
261: });
262: 
263: // With custom validation
264: const createProxySchemaWithValidation = createProxySchema.refine(
265:     (data) => new Date(data.expiresAt) > new Date(data.startsAt),
266:     {
267:         message: 'expiresAt must be after startsAt',
268:         path: ['expiresAt'],
269:     }
270: );
271: ```
272: 
273: ### Workflow Validation
274: 
275: ```typescript
276: // Workflow start schema
277: const startWorkflowSchema = z.object({
278:     workflowCode: z.string().min(1),
279:     entityType: z.enum(['Post', 'User', 'Comment']),
280:     entityID: z.number().int().positive(),
281:     dryRun: z.boolean().optional().default(false),
282: });
283: 
284: // Workflow step completion schema
285: const completeStepSchema = z.object({
286:     stepInstanceID: z.number().int().positive(),
287:     answers: z.record(z.string(), z.any()),
288:     dryRun: z.boolean().optional().default(false),
289: });
290: ```
291: 
292: ---
293: 
294: ## Route-Level Validation
295: 
296: ### Pattern 1: Inline Validation
297: 
298: ```typescript
299: // routes/proxyRoutes.ts
300: import { z } from 'zod';
301: 
302: const createProxySchema = z.object({
303:     originalUserID: z.string().min(1),
304:     proxyUserID: z.string().min(1),
305:     startsAt: z.string().datetime(),
306:     expiresAt: z.string().datetime(),
307: });
308: 
309: router.post(
310:     '/',
311:     SSOMiddlewareClient.verifyLoginStatus,
312:     async (req, res) => {
313:         try {
314:             // Validate at route level
315:             const validated = createProxySchema.parse(req.body);
316: 
317:             // Delegate to service
318:             const proxy = await proxyService.createProxyRelationship(validated);
319: 
320:             res.status(201).json({ success: true, data: proxy });
321:         } catch (error) {
322:             if (error instanceof z.ZodError) {
323:                 return res.status(400).json({
324:                     success: false,
325:                     error: {
326:                         message: 'Validation failed',
327:                         details: error.errors,
328:                     },
329:                 });
330:             }
331:             handler.handleException(res, error);
332:         }
333:     }
334: );
335: ```
336: 
337: **Pros:**
338: - Quick and simple
339: - Good for simple routes
340: 
341: **Cons:**
342: - Validation logic in routes
343: - Harder to test
344: - Not reusable
345: 
346: ---
347: 
348: ## Controller Validation
349: 
350: ### Pattern 2: Controller Validation (Recommended)
351: 
352: ```typescript
353: // validators/userSchemas.ts
354: import { z } from 'zod';
355: 
356: export const createUserSchema = z.object({
357:     email: z.string().email(),
358:     name: z.string().min(2).max(100),
359:     roles: z.array(z.enum(['admin', 'operations', 'user'])),
360:     isActive: z.boolean().default(true),
361: });
362: 
363: export const updateUserSchema = z.object({
364:     email: z.string().email().optional(),
365:     name: z.string().min(2).max(100).optional(),
366:     roles: z.array(z.enum(['admin', 'operations', 'user'])).optional(),
367:     isActive: z.boolean().optional(),
368: });
369: 
370: export type CreateUserDTO = z.infer<typeof createUserSchema>;
371: export type UpdateUserDTO = z.infer<typeof updateUserSchema>;
372: ```
373: 
374: ```typescript
375: // controllers/UserController.ts
376: import { Request, Response } from 'express';
377: import { BaseController } from './BaseController';
378: import { UserService } from '../services/userService';
379: import { createUserSchema, updateUserSchema } from '../validators/userSchemas';
380: import { z } from 'zod';
381: 
382: export class UserController extends BaseController {
383:     private userService: UserService;
384: 
385:     constructor() {
386:         super();
387:         this.userService = new UserService();
388:     }
389: 
390:     async createUser(req: Request, res: Response): Promise<void> {
391:         try {
392:             // Validate input
393:             const validated = createUserSchema.parse(req.body);
394: 
395:             // Call service
396:             const user = await this.userService.createUser(validated);
397: 
398:             this.handleSuccess(res, user, 'User created successfully', 201);
399:         } catch (error) {
400:             if (error instanceof z.ZodError) {
401:                 // Handle validation errors with 400 status
402:                 return this.handleError(error, res, 'createUser', 400);
403:             }
404:             this.handleError(error, res, 'createUser');
405:         }
406:     }
407: 
408:     async updateUser(req: Request, res: Response): Promise<void> {
409:         try {
410:             // Validate params and body
411:             const userId = req.params.id;
412:             const validated = updateUserSchema.parse(req.body);
413: 
414:             const user = await this.userService.updateUser(userId, validated);
415: 
416:             this.handleSuccess(res, user, 'User updated successfully');
417:         } catch (error) {
418:             if (error instanceof z.ZodError) {
419:                 return this.handleError(error, res, 'updateUser', 400);
420:             }
421:             this.handleError(error, res, 'updateUser');
422:         }
423:     }
424: }
425: ```
426: 
427: **Pros:**
428: - Clean separation
429: - Reusable schemas
430: - Easy to test
431: - Type-safe DTOs
432: 
433: **Cons:**
434: - More files to manage
435: 
436: ---
437: 
438: ## DTO Pattern
439: 
440: ### Type Inference from Schemas
441: 
442: ```typescript
443: import { z } from 'zod';
444: 
445: // Define schema
446: const createUserSchema = z.object({
447:     email: z.string().email(),
448:     name: z.string(),
449:     age: z.number().int().positive(),
450: });
451: 
452: // Infer TypeScript type from schema
453: type CreateUserDTO = z.infer<typeof createUserSchema>;
454: 
455: // Equivalent to:
456: // type CreateUserDTO = {
457: //     email: string;
458: //     name: string;
459: //     age: number;
460: // }
461: 
462: // Use in service
463: class UserService {
464:     async createUser(data: CreateUserDTO): Promise<User> {
465:         // data is fully typed!
466:         console.log(data.email); // ✅ TypeScript knows this exists
467:         console.log(data.invalid); // ❌ TypeScript error!
468:     }
469: }
470: ```
471: 
472: ### Input vs Output Types
473: 
474: ```typescript
475: // Input schema (what API receives)
476: const createUserInputSchema = z.object({
477:     email: z.string().email(),
478:     name: z.string(),
479:     password: z.string().min(8),
480: });
481: 
482: // Output schema (what API returns)
483: const userOutputSchema = z.object({
484:     id: z.string().uuid(),
485:     email: z.string().email(),
486:     name: z.string(),
487:     createdAt: z.string().datetime(),
488:     // password excluded!
489: });
490: 
491: type CreateUserInput = z.infer<typeof createUserInputSchema>;
492: type UserOutput = z.infer<typeof userOutputSchema>;
493: ```
494: 
495: ---
496: 
497: ## Error Handling
498: 
499: ### Zod Error Format
500: 
501: ```typescript
502: try {
503:     const validated = schema.parse(data);
504: } catch (error) {
505:     if (error instanceof z.ZodError) {
506:         console.log(error.errors);
507:         // [
508:         //   {
509:         //     code: 'invalid_type',
510:         //     expected: 'string',
511:         //     received: 'number',
512:         //     path: ['email'],
513:         //     message: 'Expected string, received number'
514:         //   }
515:         // ]
516:     }
517: }
518: ```
519: 
520: ### Custom Error Messages
521: 
522: ```typescript
523: const userSchema = z.object({
524:     email: z.string().email({ message: 'Please provide a valid email address' }),
525:     name: z.string().min(2, { message: 'Name must be at least 2 characters' }),
526:     age: z.number().int().positive({ message: 'Age must be a positive number' }),
527: });
528: ```
529: 
530: ### Formatted Error Response
531: 
532: ```typescript
533: // Helper function to format Zod errors
534: function formatZodError(error: z.ZodError) {
535:     return {
536:         message: 'Validation failed',
537:         errors: error.errors.map((err) => ({
538:             field: err.path.join('.'),
539:             message: err.message,
540:             code: err.code,
541:         })),
542:     };
543: }
544: 
545: // In controller
546: catch (error) {
547:     if (error instanceof z.ZodError) {
548:         return res.status(400).json({
549:             success: false,
550:             error: formatZodError(error),
551:         });
552:     }
553: }
554: 
555: // Response example:
556: // {
557: //   "success": false,
558: //   "error": {
559: //     "message": "Validation failed",
560: //     "errors": [
561: //       {
562: //         "field": "email",
563: //         "message": "Invalid email",
564: //         "code": "invalid_string"
565: //       }
566: //     ]
567: //   }
568: // }
569: ```
570: 
571: ---
572: 
573: ## Advanced Patterns
574: 
575: ### Conditional Validation
576: 
577: ```typescript
578: // Validate based on other field values
579: const submissionSchema = z.object({
580:     type: z.enum(['NEW', 'UPDATE']),
581:     postId: z.number().optional(),
582: }).refine(
583:     (data) => {
584:         // If type is UPDATE, postId is required
585:         if (data.type === 'UPDATE') {
586:             return data.postId !== undefined;
587:         }
588:         return true;
589:     },
590:     {
591:         message: 'postId is required when type is UPDATE',
592:         path: ['postId'],
593:     }
594: );
595: ```
596: 
597: ### Transform Data
598: 
599: ```typescript
600: // Transform strings to numbers
601: const userSchema = z.object({
602:     name: z.string(),
603:     age: z.string().transform((val) => parseInt(val, 10)),
604: });
605: 
606: // Transform dates
607: const eventSchema = z.object({
608:     name: z.string(),
609:     date: z.string().transform((str) => new Date(str)),
610: });
611: ```
612: 
613: ### Preprocess Data
614: 
615: ```typescript
616: // Trim strings before validation
617: const userSchema = z.object({
618:     email: z.preprocess(
619:         (val) => typeof val === 'string' ? val.trim().toLowerCase() : val,
620:         z.string().email()
621:     ),
622:     name: z.preprocess(
623:         (val) => typeof val === 'string' ? val.trim() : val,
624:         z.string().min(2)
625:     ),
626: });
627: ```
628: 
629: ### Union Types
630: 
631: ```typescript
632: // Multiple possible types
633: const idSchema = z.union([z.string(), z.number()]);
634: 
635: // Discriminated unions
636: const notificationSchema = z.discriminatedUnion('type', [
637:     z.object({
638:         type: z.literal('email'),
639:         recipient: z.string().email(),
640:         subject: z.string(),
641:     }),
642:     z.object({
643:         type: z.literal('sms'),
644:         phoneNumber: z.string(),
645:         message: z.string(),
646:     }),
647: ]);
648: ```
649: 
650: ### Recursive Schemas
651: 
652: ```typescript
653: // For nested structures like trees
654: type Category = {
655:     id: number;
656:     name: string;
657:     children?: Category[];
658: };
659: 
660: const categorySchema: z.ZodType<Category> = z.lazy(() =>
661:     z.object({
662:         id: z.number(),
663:         name: z.string(),
664:         children: z.array(categorySchema).optional(),
665:     })
666: );
667: ```
668: 
669: ### Schema Composition
670: 
671: ```typescript
672: // Base schemas
673: const timestampsSchema = z.object({
674:     createdAt: z.string().datetime(),
675:     updatedAt: z.string().datetime(),
676: });
677: 
678: const auditSchema = z.object({
679:     createdBy: z.string(),
680:     updatedBy: z.string(),
681: });
682: 
683: // Compose schemas
684: const userSchema = z.object({
685:     id: z.string(),
686:     email: z.string().email(),
687:     name: z.string(),
688: }).merge(timestampsSchema).merge(auditSchema);
689: 
690: // Extend schemas
691: const adminUserSchema = userSchema.extend({
692:     adminLevel: z.number().int().min(1).max(5),
693:     permissions: z.array(z.string()),
694: });
695: 
696: // Pick specific fields
697: const publicUserSchema = userSchema.pick({
698:     id: true,
699:     name: true,
700:     // email excluded
701: });
702: 
703: // Omit fields
704: const userWithoutTimestamps = userSchema.omit({
705:     createdAt: true,
706:     updatedAt: true,
707: });
708: ```
709: 
710: ### Validation Middleware
711: 
712: ```typescript
713: // Create reusable validation middleware
714: import { Request, Response, NextFunction } from 'express';
715: import { z } from 'zod';
716: 
717: export function validateBody<T extends z.ZodType>(schema: T) {
718:     return (req: Request, res: Response, next: NextFunction) => {
719:         try {
720:             req.body = schema.parse(req.body);
721:             next();
722:         } catch (error) {
723:             if (error instanceof z.ZodError) {
724:                 return res.status(400).json({
725:                     success: false,
726:                     error: {
727:                         message: 'Validation failed',
728:                         details: error.errors,
729:                     },
730:                 });
731:             }
732:             next(error);
733:         }
734:     };
735: }
736: 
737: // Usage
738: router.post('/users',
739:     validateBody(createUserSchema),
740:     async (req, res) => {
741:         // req.body is validated and typed!
742:         const user = await userService.createUser(req.body);
743:         res.json({ success: true, data: user });
744:     }
745: );
746: ```
747: 
748: ---
749: 
750: **Related Files:**
751: - SKILL.md - Main guide
752: - [routing-and-controllers.md](routing-and-controllers.md) - Using validation in controllers
753: - [services-and-repositories.md](services-and-repositories.md) - Using DTOs in services
754: - [async-and-errors.md](async-and-errors.md) - Error handling patterns
````

## File: typescript/scripts/component_generator.py
````python
  1: import argparse
  2: import os
  3: import re
  4: import sys
  5: from pathlib import Path
  6: from datetime import datetime
  7: 
  8: 
  9: 
 10: TEMPLATES = {
 11:     "client": '''\'use client\';
 12: 
 13: import {{ useState }} from 'react';
 14: import {{ cn }} from '@/lib/utils';
 15: 
 16: interface {name}Props {{
 17:   className?: string;
 18:   children?: React.ReactNode;
 19: }}
 20: 
 21: export function {name}({{ className, children }}: {name}Props) {{
 22:   return (
 23:     <div className={{cn('', className)}}>
 24:       {{children}}
 25:     </div>
 26:   );
 27: }}
 28: ''',
 29: 
 30:     "server": '''import {{ cn }} from '@/lib/utils';
 31: 
 32: interface {name}Props {{
 33:   className?: string;
 34:   children?: React.ReactNode;
 35: }}
 36: 
 37: export async function {name}({{ className, children }}: {name}Props) {{
 38:   return (
 39:     <div className={{cn('', className)}}>
 40:       {{children}}
 41:     </div>
 42:   );
 43: }}
 44: ''',
 45: 
 46:     "hook": '''import {{ useState, useEffect, useCallback }} from 'react';
 47: 
 48: interface Use{name}Options {{
 49:   // Add options here
 50: }}
 51: 
 52: interface Use{name}Return {{
 53:   // Add return type here
 54:   isLoading: boolean;
 55:   error: Error | null;
 56: }}
 57: 
 58: export function use{name}(options: Use{name}Options = {{}}): Use{name}Return {{
 59:   const [isLoading, setIsLoading] = useState(false);
 60:   const [error, setError] = useState<Error | null>(null);
 61: 
 62:   useEffect(() => {{
 63:     // Effect logic here
 64:   }}, []);
 65: 
 66:   return {{
 67:     isLoading,
 68:     error,
 69:   }};
 70: }}
 71: ''',
 72: 
 73:     "test": '''import {{ render, screen }} from '@testing-library/react';
 74: import userEvent from '@testing-library/user-event';
 75: import {{ {name} }} from './{name}';
 76: 
 77: describe('{name}', () => {{
 78:   it('renders correctly', () => {{
 79:     render(<{name}>Test content</{name}>);
 80:     expect(screen.getByText('Test content')).toBeInTheDocument();
 81:   }});
 82: 
 83:   it('applies custom className', () => {{
 84:     render(<{name} className="custom-class">Content</{name}>);
 85:     expect(screen.getByText('Content').parentElement).toHaveClass('custom-class');
 86:   }});
 87: 
 88:   // Add more tests here
 89: }});
 90: ''',
 91: 
 92:     "story": '''import type {{ Meta, StoryObj }} from '@storybook/react';
 93: import {{ {name} }} from './{name}';
 94: 
 95: const meta: Meta<typeof {name}> = {{
 96:   title: 'Components/{name}',
 97:   component: {name},
 98:   tags: ['autodocs'],
 99:   argTypes: {{
100:     className: {{
101:       control: 'text',
102:       description: 'Additional CSS classes',
103:     }},
104:   }},
105: }};
106: 
107: export default meta;
108: type Story = StoryObj<typeof {name}>;
109: 
110: export const Default: Story = {{
111:   args: {{
112:     children: 'Default content',
113:   }},
114: }};
115: 
116: export const WithCustomClass: Story = {{
117:   args: {{
118:     className: 'bg-blue-100 p-4',
119:     children: 'Styled content',
120:   }},
121: }};
122: ''',
123: 
124:     "index": '''export {{ {name} }} from './{name}';
125: export type {{ {name}Props }} from './{name}';
126: ''',
127: }
128: 
129: _COMPONENT_NAME_RE = re.compile(r"^[A-Za-z][A-Za-z0-9_-]*$")
130: 
131: 
132: def _safe_component_name(name: str) -> str:
133:     name = name.strip()
134:     if not _COMPONENT_NAME_RE.fullmatch(name):
135:         raise ValueError("Component name must start with a letter and contain only letters, numbers, hyphens, or underscores")
136:     return name
137: 
138: 
139: def _safe_component_dir(output_dir: Path, pascal_name: str, flat: bool) -> Path:
140:     output_root = output_dir.resolve()
141:     component_dir = output_root if flat else (output_root / pascal_name).resolve()
142:     component_dir.relative_to(output_root)
143:     return component_dir
144: 
145: 
146: def _safe_output_dir(raw_dir: str) -> Path:
147:     raw = str(raw_dir).strip()
148:     if "\x00" in raw:
149:         raise ValueError("Output directory contains an invalid null byte")
150:     parts = Path(raw).parts
151:     if any(part == ".." for part in parts):
152:         raise ValueError("Output directory must not contain '..' segments")
153:     return Path(raw).expanduser().resolve()
154: 
155: 
156: def _safe_component_file(component_dir: Path, filename: str) -> Path:
157:     if "/" in filename or "\\" in filename or "\x00" in filename or ".." in filename:
158:         raise ValueError(f"Unsafe generated filename: {filename}")
159:     target = (component_dir / filename).resolve()
160:     target.relative_to(component_dir.resolve())
161:     return target
162: 
163: 
164: def to_pascal_case(name: str) -> str:
165:     """Convert string to PascalCase."""
166:     name = _safe_component_name(name)
167:     # Handle kebab-case and snake_case
168:     words = name.replace('-', '_').split('_')
169:     return ''.join(word.capitalize() for word in words)
170: 
171: 
172: def to_kebab_case(name: str) -> str:
173:     """Convert PascalCase to kebab-case."""
174:     result = []
175:     for i, char in enumerate(name):
176:         if char.isupper() and i > 0:
177:             result.append('-')
178:         result.append(char.lower())
179:     return ''.join(result)
180: 
181: 
182: def generate_component(
183:     name: str,
184:     output_dir: Path,
185:     component_type: str = "client",
186:     with_test: bool = False,
187:     with_story: bool = False,
188:     with_index: bool = True,
189:     flat: bool = False,
190: ) -> dict:
191: 
192:     pascal_name = to_pascal_case(name)
193:     kebab_name = to_kebab_case(pascal_name)
194: 
195: 
196:     component_dir = _safe_component_dir(output_dir, pascal_name, flat)
197: 
198:     files_created = []
199: 
200: 
201:     component_dir.mkdir(parents=True, exist_ok=True)
202: 
203: 
204:     if component_type == "hook":
205:         main_file = _safe_component_file(component_dir, f"use{pascal_name}.ts")
206:         template = TEMPLATES["hook"]
207:     else:
208:         main_file = _safe_component_file(component_dir, f"{pascal_name}.tsx")
209:         template = TEMPLATES[component_type]
210: 
211:     content = template.format(name=pascal_name)
212:     main_file.write_text(content)
213:     files_created.append(str(main_file))
214: 
215: 
216:     if with_test and component_type != "hook":
217:         test_file = _safe_component_file(component_dir, f"{pascal_name}.test.tsx")
218:         test_content = TEMPLATES["test"].format(name=pascal_name)
219:         test_file.write_text(test_content)
220:         files_created.append(str(test_file))
221: 
222: 
223:     if with_story and component_type != "hook":
224:         story_file = _safe_component_file(component_dir, f"{pascal_name}.stories.tsx")
225:         story_content = TEMPLATES["story"].format(name=pascal_name)
226:         story_file.write_text(story_content)
227:         files_created.append(str(story_file))
228: 
229: 
230:     if with_index and not flat:
231:         index_file = _safe_component_file(component_dir, "index.ts")
232:         index_content = TEMPLATES["index"].format(name=pascal_name)
233:         index_file.write_text(index_content)
234:         files_created.append(str(index_file))
235: 
236:     return {
237:         "name": pascal_name,
238:         "type": component_type,
239:         "directory": str(component_dir),
240:         "files": files_created,
241:     }
242: 
243: 
244: def print_result(result: dict, verbose: bool = False) -> None:
245: 
246:     print(f"\n{'='*50}")
247:     print(f"Component Generated: {result['name']}")
248:     print(f"{'='*50}")
249:     print(f"Type: {result['type']}")
250:     print(f"Directory: {result['directory']}")
251:     print(f"\nFiles created:")
252:     for file in result['files']:
253:         print(f"  - {file}")
254:     print(f"{'='*50}\n")
255: 
256: 
257:     if result['type'] != 'hook':
258:         print("Usage:")
259:         print(f"  import {{ {result['name']} }} from '@/components/{result['name']}';")
260:         print(f"\n  <{result['name']}>Content</{result['name']}>")
261:     else:
262:         print("Usage:")
263:         print(f"  import {{ use{result['name']} }} from '@/hooks/use{result['name']}';")
264:         print(f"\n  const {{ isLoading, error }} = use{result['name']}();")
265: 
266: 
267: def self_test() -> None:
268:     assert to_pascal_case("product-card") == "ProductCard"
269:     for bad_name in ("../Card", "Bad.Name", "", "1Card"):
270:         try:
271:             to_pascal_case(bad_name)
272:         except ValueError:
273:             pass
274:         else:
275:             raise AssertionError(f"accepted unsafe component name: {bad_name!r}")
276: 
277: 
278: def main():
279:     parser = argparse.ArgumentParser(
280:         description="Generate React/Next.js components with TypeScript and Tailwind CSS"
281:     )
282:     parser.add_argument(
283:         "name",
284:         nargs="?",
285:         help="Component name (PascalCase or kebab-case)"
286:     )
287:     parser.add_argument(
288:         "--self-test",
289:         action="store_true",
290:         help="Run safety self-checks"
291:     )
292:     parser.add_argument(
293:         "--dir", "-d",
294:         default="src/components",
295:         help="Output directory (default: src/components)"
296:     )
297:     parser.add_argument(
298:         "--type", "-t",
299:         choices=["client", "server", "hook"],
300:         default="client",
301:         help="Component type (default: client)"
302:     )
303:     parser.add_argument(
304:         "--with-test",
305:         action="store_true",
306:         help="Generate test file"
307:     )
308:     parser.add_argument(
309:         "--with-story",
310:         action="store_true",
311:         help="Generate Storybook story file"
312:     )
313:     parser.add_argument(
314:         "--no-index",
315:         action="store_true",
316:         help="Skip generating index.ts file"
317:     )
318:     parser.add_argument(
319:         "--flat",
320:         action="store_true",
321:         help="Create files directly in output dir without subdirectory"
322:     )
323:     parser.add_argument(
324:         "--dry-run",
325:         action="store_true",
326:         help="Show what would be generated without creating files"
327:     )
328:     parser.add_argument(
329:         "--verbose", "-v",
330:         action="store_true",
331:         help="Enable verbose output"
332:     )
333: 
334:     args = parser.parse_args()
335: 
336:     if args.self_test:
337:         self_test()
338:         return
339: 
340:     if not args.name:
341:         parser.error("name is required unless --self-test is used")
342: 
343:     output_dir = _safe_output_dir(args.dir)
344:     pascal_name = to_pascal_case(args.name)
345: 
346:     if args.dry_run:
347:         print(f"\nDry run - would generate:")
348:         print(f"  Component: {pascal_name}")
349:         print(f"  Type: {args.type}")
350:         print(f"  Directory: {output_dir / pascal_name if not args.flat else output_dir}")
351:         print(f"  Test: {'Yes' if args.with_test else 'No'}")
352:         print(f"  Story: {'Yes' if args.with_story else 'No'}")
353:         return
354: 
355:     try:
356:         result = generate_component(
357:             name=args.name,
358:             output_dir=output_dir,
359:             component_type=args.type,
360:             with_test=args.with_test,
361:             with_story=args.with_story,
362:             with_index=not args.no_index,
363:             flat=args.flat,
364:         )
365:         print_result(result, args.verbose)
366: 
367:     except Exception as e:
368:         print(f"Error: {e}", file=sys.stderr)
369:         sys.exit(1)
370: 
371: 
372: if __name__ == "__main__":
373:     main()
````

## File: typescript/scripts/ts_diagnostic.py
````python
  1: import subprocess
  2: import sys
  3: import os
  4: import json
  5: from pathlib import Path
  6: 
  7: def run_cmd(cmd: str) -> str:
  8: 
  9:     try:
 10:         result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
 11:         return result.stdout + result.stderr
 12:     except Exception as e:
 13:         return str(e)
 14: 
 15: def check_versions():
 16: 
 17:     print("\n📦 Versions:")
 18:     print("-" * 40)
 19: 
 20:     ts_version = run_cmd("npx tsc --version 2>/dev/null").strip()
 21:     node_version = run_cmd("node -v 2>/dev/null").strip()
 22: 
 23:     print(f"  TypeScript: {ts_version or 'Not found'}")
 24:     print(f"  Node.js: {node_version or 'Not found'}")
 25: 
 26: def check_tsconfig():
 27:     """Analyze tsconfig.json settings."""
 28:     print("\n⚙️ TSConfig Analysis:")
 29:     print("-" * 40)
 30: 
 31:     tsconfig_path = Path("tsconfig.json")
 32:     if not tsconfig_path.exists():
 33:         print("⚠️ tsconfig.json not found")
 34:         return
 35: 
 36:     try:
 37:         with open(tsconfig_path) as f:
 38:             config = json.load(f)
 39: 
 40:         compiler_opts = config.get("compilerOptions", {})
 41: 
 42: 
 43:         if compiler_opts.get("strict"):
 44:             print("✅ Strict mode enabled")
 45:         else:
 46:             print("⚠️ Strict mode NOT enabled")
 47: 
 48: 
 49:         flags = {
 50:             "noUncheckedIndexedAccess": "Unchecked index access protection",
 51:             "noImplicitOverride": "Implicit override protection",
 52:             "skipLibCheck": "Skip lib check (performance)",
 53:             "incremental": "Incremental compilation"
 54:         }
 55: 
 56:         for flag, desc in flags.items():
 57:             status = "✅" if compiler_opts.get(flag) else "⚪"
 58:             print(f"  {status} {desc}: {compiler_opts.get(flag, 'not set')}")
 59: 
 60:         # Check module settings
 61:         print(f"\n  Module: {compiler_opts.get('module', 'not set')}")
 62:         print(f"  Module Resolution: {compiler_opts.get('moduleResolution', 'not set')}")
 63:         print(f"  Target: {compiler_opts.get('target', 'not set')}")
 64: 
 65:     except json.JSONDecodeError:
 66:         print("❌ Invalid JSON in tsconfig.json")
 67: 
 68: def check_tooling():
 69: 
 70:     print("\n🛠️ Tooling Detection:")
 71:     print("-" * 40)
 72: 
 73:     pkg_path = Path("package.json")
 74:     if not pkg_path.exists():
 75:         print("⚠️ package.json not found")
 76:         return
 77: 
 78:     try:
 79:         with open(pkg_path) as f:
 80:             pkg = json.load(f)
 81: 
 82:         all_deps = {**pkg.get("dependencies", {}), **pkg.get("devDependencies", {})}
 83: 
 84:         tools = {
 85:             "biome": "Biome (linter/formatter)",
 86:             "eslint": "ESLint",
 87:             "prettier": "Prettier",
 88:             "vitest": "Vitest (testing)",
 89:             "jest": "Jest (testing)",
 90:             "turborepo": "Turborepo (monorepo)",
 91:             "turbo": "Turbo (monorepo)",
 92:             "nx": "Nx (monorepo)",
 93:             "lerna": "Lerna (monorepo)"
 94:         }
 95: 
 96:         for tool, desc in tools.items():
 97:             for dep in all_deps:
 98:                 if tool in dep.lower():
 99:                     print(f"  ✅ {desc}")
100:                     break
101: 
102:     except json.JSONDecodeError:
103:         print("❌ Invalid JSON in package.json")
104: 
105: def check_monorepo():
106: 
107:     print("\n📦 Monorepo Check:")
108:     print("-" * 40)
109: 
110:     indicators = [
111:         ("pnpm-workspace.yaml", "PNPM Workspace"),
112:         ("lerna.json", "Lerna"),
113:         ("nx.json", "Nx"),
114:         ("turbo.json", "Turborepo")
115:     ]
116: 
117:     found = False
118:     for file, name in indicators:
119:         if Path(file).exists():
120:             print(f"  ✅ {name} detected")
121:             found = True
122: 
123:     if not found:
124:         print("  ⚪ No monorepo configuration detected")
125: 
126: def check_type_errors():
127: 
128:     print("\n🔍 Type Check:")
129:     print("-" * 40)
130: 
131:     result = run_cmd("npx tsc --noEmit 2>&1 | head -20")
132:     if "error TS" in result:
133:         errors = result.count("error TS")
134:         print(f"  ❌ {errors}+ type errors found")
135:         print(result[:500])
136:     else:
137:         print("  ✅ No type errors")
138: 
139: def check_any_usage():
140: 
141:     print("\n⚠️ 'any' Type Usage:")
142:     print("-" * 40)
143: 
144:     result = run_cmd("grep -r ': any' --include='*.ts' --include='*.tsx' src/ 2>/dev/null | wc -l")
145:     count = result.strip()
146:     if count and count != "0":
147:         print(f"  ⚠️ Found {count} occurrences of ': any'")
148:         sample = run_cmd("grep -rn ': any' --include='*.ts' --include='*.tsx' src/ 2>/dev/null | head -5")
149:         if sample:
150:             print(sample)
151:     else:
152:         print("  ✅ No explicit 'any' types found")
153: 
154: def check_type_assertions():
155: 
156:     print("\n⚠️ Type Assertions (as):")
157:     print("-" * 40)
158: 
159:     result = run_cmd("grep -r ' as ' --include='*.ts' --include='*.tsx' src/ 2>/dev/null | grep -v 'import' | wc -l")
160:     count = result.strip()
161:     if count and count != "0":
162:         print(f"  ⚠️ Found {count} type assertions")
163:     else:
164:         print("  ✅ No type assertions found")
165: 
166: def check_performance():
167: 
168:     print("\n⏱️ Type Check Performance:")
169:     print("-" * 40)
170: 
171:     result = run_cmd("npx tsc --extendedDiagnostics --noEmit 2>&1 | grep -E 'Check time|Files:|Lines:|Nodes:'")
172:     if result.strip():
173:         for line in result.strip().split('\n'):
174:             print(f"  {line}")
175:     else:
176:         print("  ⚠️ Could not measure performance")
177: 
178: def main():
179:     print("=" * 50)
180:     print("🔍 TypeScript Project Diagnostic Report")
181:     print("=" * 50)
182: 
183:     check_versions()
184:     check_tsconfig()
185:     check_tooling()
186:     check_monorepo()
187:     check_any_usage()
188:     check_type_assertions()
189:     check_type_errors()
190:     check_performance()
191: 
192:     print("\n" + "=" * 50)
193:     print("✅ Diagnostic Complete")
194:     print("=" * 50)
195: 
196: if __name__ == "__main__":
197:     main()
````

## File: typescript/scripts/type_coverage.py
````python
  1: import sys
  2: import re
  3: import subprocess
  4: from pathlib import Path
  5: 
  6: 
  7: try:
  8:     sys.stdout.reconfigure(encoding='utf-8', errors='replace')
  9:     sys.stderr.reconfigure(encoding='utf-8', errors='replace')
 10: except AttributeError:
 11:     pass
 12: 
 13: def check_typescript_coverage(project_path: Path) -> dict:
 14: 
 15:     issues = []
 16:     passed = []
 17:     stats = {'any_count': 0, 'untyped_functions': 0, 'total_functions': 0}
 18: 
 19:     ts_files = list(project_path.rglob("*.ts")) + list(project_path.rglob("*.tsx"))
 20:     ts_files = [f for f in ts_files if 'node_modules' not in str(f) and '.d.ts' not in str(f)]
 21: 
 22:     if not ts_files:
 23:         return {'type': 'typescript', 'files': 0, 'passed': [], 'issues': ["[!] No TypeScript files found"], 'stats': stats}
 24: 
 25:     for file_path in ts_files[:30]:
 26:         try:
 27:             content = file_path.read_text(encoding='utf-8', errors='ignore')
 28: 
 29: 
 30:             any_matches = re.findall(r':\s*any\b', content)
 31:             stats['any_count'] += len(any_matches)
 32: 
 33: 
 34: 
 35:             untyped = re.findall(r'function\s+\w+\s*\([^)]*\)\s*{', content)
 36:             # Arrow functions without types: const fn = (x) => or (x) =>
 37:             untyped += re.findall(r'=\s*\([^:)]*\)\s*=>', content)
 38:             stats['untyped_functions'] += len(untyped)
 39: 
 40: 
 41:             typed = re.findall(r'function\s+\w+\s*\([^)]*\)\s*:\s*\w+', content)
 42:             typed += re.findall(r':\s*\([^)]*\)\s*=>\s*\w+', content)
 43:             stats['total_functions'] += len(typed) + len(untyped)
 44: 
 45:         except Exception:
 46:             continue
 47: 
 48: 
 49:     if stats['any_count'] == 0:
 50:         passed.append("[OK] No 'any' types found")
 51:     elif stats['any_count'] <= 5:
 52:         issues.append(f"[!] {stats['any_count']} 'any' types found (acceptable)")
 53:     else:
 54:         issues.append(f"[X] {stats['any_count']} 'any' types found (too many)")
 55: 
 56:     if stats['total_functions'] > 0:
 57:         typed_ratio = (stats['total_functions'] - stats['untyped_functions']) / stats['total_functions'] * 100
 58:         if typed_ratio >= 80:
 59:             passed.append(f"[OK] Type coverage: {typed_ratio:.0f}%")
 60:         elif typed_ratio >= 50:
 61:             issues.append(f"[!] Type coverage: {typed_ratio:.0f}% (improve)")
 62:         else:
 63:             issues.append(f"[X] Type coverage: {typed_ratio:.0f}% (too low)")
 64: 
 65:     passed.append(f"[OK] Analyzed {len(ts_files)} TypeScript files")
 66: 
 67:     return {'type': 'typescript', 'files': len(ts_files), 'passed': passed, 'issues': issues, 'stats': stats}
 68: 
 69: def check_python_coverage(project_path: Path) -> dict:
 70: 
 71:     issues = []
 72:     passed = []
 73:     stats = {'untyped_functions': 0, 'typed_functions': 0, 'any_count': 0}
 74: 
 75:     py_files = list(project_path.rglob("*.py"))
 76:     py_files = [f for f in py_files if not any(x in str(f) for x in ['venv', '__pycache__', '.git', 'node_modules'])]
 77: 
 78:     if not py_files:
 79:         return {'type': 'python', 'files': 0, 'passed': [], 'issues': ["[!] No Python files found"], 'stats': stats}
 80: 
 81:     for file_path in py_files[:30]:
 82:         try:
 83:             content = file_path.read_text(encoding='utf-8', errors='ignore')
 84: 
 85: 
 86:             any_matches = re.findall(r':\s*Any\b', content)
 87:             stats['any_count'] += len(any_matches)
 88: 
 89: 
 90:             typed_funcs = re.findall(r'def\s+\w+\s*\([^)]*:[^)]+\)', content)
 91:             typed_funcs += re.findall(r'def\s+\w+\s*\([^)]*\)\s*->', content)
 92:             stats['typed_functions'] += len(typed_funcs)
 93: 
 94: 
 95:             all_funcs = re.findall(r'def\s+\w+\s*\(', content)
 96:             stats['untyped_functions'] += len(all_funcs) - len(typed_funcs)
 97: 
 98:         except Exception:
 99:             continue
100: 
101:     total = stats['typed_functions'] + stats['untyped_functions']
102: 
103:     if total > 0:
104:         typed_ratio = stats['typed_functions'] / total * 100
105:         if typed_ratio >= 70:
106:             passed.append(f"[OK] Type hints coverage: {typed_ratio:.0f}%")
107:         elif typed_ratio >= 40:
108:             issues.append(f"[!] Type hints coverage: {typed_ratio:.0f}%")
109:         else:
110:             issues.append(f"[X] Type hints coverage: {typed_ratio:.0f}% (add type hints)")
111: 
112:     if stats['any_count'] == 0:
113:         passed.append("[OK] No 'Any' types found")
114:     elif stats['any_count'] <= 3:
115:         issues.append(f"[!] {stats['any_count']} 'Any' types found")
116:     else:
117:         issues.append(f"[X] {stats['any_count']} 'Any' types found")
118: 
119:     passed.append(f"[OK] Analyzed {len(py_files)} Python files")
120: 
121:     return {'type': 'python', 'files': len(py_files), 'passed': passed, 'issues': issues, 'stats': stats}
122: 
123: def main():
124:     target = sys.argv[1] if len(sys.argv) > 1 else "."
125:     project_path = Path(target)
126: 
127:     print("\n" + "=" * 60)
128:     print("  TYPE COVERAGE CHECKER")
129:     print("=" * 60 + "\n")
130: 
131:     results = []
132: 
133: 
134:     ts_result = check_typescript_coverage(project_path)
135:     if ts_result['files'] > 0:
136:         results.append(ts_result)
137: 
138: 
139:     py_result = check_python_coverage(project_path)
140:     if py_result['files'] > 0:
141:         results.append(py_result)
142: 
143:     if not results:
144:         print("[!] No TypeScript or Python files found.")
145:         sys.exit(0)
146: 
147: 
148:     critical_issues = 0
149:     for result in results:
150:         print(f"\n[{result['type'].upper()}]")
151:         print("-" * 40)
152:         for item in result['passed']:
153:             print(f"  {item}")
154:         for item in result['issues']:
155:             print(f"  {item}")
156:             if item.startswith("[X]"):
157:                 critical_issues += 1
158: 
159:     print("\n" + "=" * 60)
160:     if critical_issues == 0:
161:         print("[OK] TYPE COVERAGE: ACCEPTABLE")
162:         sys.exit(0)
163:     else:
164:         print(f"[X] TYPE COVERAGE: {critical_issues} critical issues")
165:         sys.exit(1)
166: 
167: if __name__ == "__main__":
168:     main()
````

## File: typescript/README.md
````markdown
1: # TypeScript master skill
2: 
3: Install/import the `typescript/` directory containing `SKILL.md` as one skill, or upload the ZIP where skill archive import is supported. Internal `GUIDE.md` files are routed by the master and are not separate skills.
4: 
5: The package contains five specialist guides, thirteen shared references, four specialist resources, and three Python utility scripts. Recovered frontend/backend documentation is included selectively to close the original reference graph; the two complete-example files have domain-specific names to avoid collisions.
6: 
7: See [SKILL.md](SKILL.md) for all routes and resources. The original technical bodies and utility scripts are retained except for targeted routing, link and attribution edits. Example project dependencies and tools are not bundled.
````

## File: typescript/SKILL.md
````markdown
 1: ---
 2: name: typescript
 3: description: TypeScript and JavaScript engineering master skill for idiomatic code, advanced types, enterprise contracts, compiler diagnostics, module resolution, monorepos, migrations, project scaffolding, React and Node.js patterns, runtime validation, strict configuration, and diagnostic utilities.
 4: ---
 5: 
 6: # TypeScript Master Skill
 7: 
 8: Select the relevant route below and read the linked guide or reference before implementation. Combine routes when a task spans concerns; do not load every document by default. All paths are relative to this file unless otherwise stated. Guides are internal resources, not separately invoked skills.
 9: 
10: ## Task router
11: 
12: | Task | Primary destination |
13: |---|---|
14: | Language fundamentals, idioms, async, functions, anti-patterns | [Core](guides/typescript-core/GUIDE.md) |
15: | Generics, conditional and mapped types, inference, reusable type utilities | [Advanced Types](guides/typescript-advanced-types/GUIDE.md) |
16: | Enterprise architecture, public contracts, decorators, strictness | [Pro](guides/typescript-pro/GUIDE.md) |
17: | Compiler diagnostics, performance, ESM/CJS, migrations, monorepos | [Expert](guides/typescript-expert/GUIDE.md) |
18: | Node.js, React, Next.js, Vite and library project setup | [Scaffold](guides/typescript-scaffold/GUIDE.md) |
19: | Runtime validation, Zod schemas and DTOs | [Validation Patterns](references/validation-patterns.md) |
20: | Coding standards and strict configuration | [TypeScript Standards](references/typescript-standards.md) |
21: | Tooling detection, diagnostics and automation | [Adapter](references/typescript-adapter.md) and scripts below |
22: 
23: ## Shared reference library
24: 
25: Frontend and backend references were recovered from the supplied development-guidelines archives. Their examples reflect their original application conventions, not universal requirements. Match the actual repository and installed versions.
26: 
27: - [Async And Errors](references/async-and-errors.md)
28: - [Backend Complete Examples](references/backend-complete-examples.md)
29: - [Component Patterns](references/component-patterns.md)
30: - [Data Fetching](references/data-fetching.md)
31: - [Database Patterns](references/database-patterns.md)
32: - [Frontend Complete Examples](references/frontend-complete-examples.md)
33: - [Loading And Error States](references/loading-and-error-states.md)
34: - [Routing And Controllers](references/routing-and-controllers.md)
35: - [Sentry And Monitoring](references/sentry-and-monitoring.md)
36: - [Services And Repositories](references/services-and-repositories.md)
37: - [Typescript Adapter](references/typescript-adapter.md)
38: - [Typescript Standards](references/typescript-standards.md)
39: - [Validation Patterns](references/validation-patterns.md)
40: 
41: ## Specialist resources
42: 
43: - [implementation-playbook.md](guides/typescript-advanced-types/resources/implementation-playbook.md)
44: - [tsconfig-strict.json](guides/typescript-expert/references/tsconfig-strict.json)
45: - [typescript-cheatsheet.md](guides/typescript-expert/references/typescript-cheatsheet.md)
46: - [utility-types.ts](guides/typescript-expert/references/utility-types.ts)
47: 
48: ## Utility scripts
49: 
50: - [Project diagnostics](scripts/ts_diagnostic.py): inspect TypeScript project and configuration.
51: - [Type coverage](scripts/type_coverage.py): heuristic source analysis, not compiler-derived coverage.
52: - [Component generator](scripts/component_generator.py): React/Next.js component scaffolding, optional tests and Storybook.
53: 
54: Inspect script source and CLI options before running; use the project root and explicit output paths as appropriate. Do not install dependencies, overwrite files, or execute mutating commands without authorization.
55: 
56: ## Execution and verification
57: 
58: Inspect existing configuration, runtime, dependency versions and conventions. Prefer project-local tooling and scripts. Make focused changes; validate with relevant type checks, lint, tests and builds. Treat bundled examples as starting points and verify compatibility with the target environment. External specialist skills and project scripts mentioned in source material are not guaranteed to be installed. Report any validation gaps.
````
