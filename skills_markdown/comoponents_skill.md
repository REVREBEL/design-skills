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
- Only files matching these patterns are included: components/**/*
- Files matching these patterns are excluded: *.test.ts, docs/**
- Files matching patterns in .gitignore are excluded
- Files matching default ignore patterns are excluded
- Code comments have been removed from supported file types
- Line numbers have been added to the beginning of each line
- Content has been formatted for parsing in markdown style
- Files are sorted by Git change count (files with more changes are at the bottom)

# Directory Structure
````
components/
  agents/
    openai.yaml
  assets/
    icon.svg
  examples/
    ui/
      accordion.tsx
      alert.tsx
      aspect-ratio.tsx
      avatar.tsx
      badge.tsx
      breadcrumb.tsx
      button.tsx
      calendar.tsx
      card.tsx
      carousel.tsx
      checkbox.tsx
      collapsible.tsx
      command.tsx
      context-menu.tsx
      dialog.tsx
      drawer.tsx
      dropdown-menu.tsx
      form.tsx
      hover-card.tsx
      input.tsx
      label.tsx
      menubar.tsx
      navigation-menu.tsx
      popover.tsx
      progress.tsx
      radio-group.tsx
      resizable.tsx
      scroll-area.tsx
      select.tsx
      separator.tsx
      sheet.tsx
      skeleton.tsx
      slider.tsx
      sonner.tsx
      switch.tsx
      table.tsx
      tabs.tsx
      textarea.tsx
      toast.tsx
      toaster.tsx
      toggle-group.tsx
      toggle.tsx
      tooltip.tsx
  guides/
    building-components/
      references/
        accessibility.mdx
        as-child.mdx
        composition.mdx
        data-attributes.mdx
        definitions.mdx
        design-tokens.mdx
        docs.mdx
        marketplaces.mdx
        npm.mdx
        polymorphism.mdx
        principles.mdx
        registry.mdx
        state.mdx
        styling.mdx
        types.mdx
      GUIDE.md
    component-architecture/
      GUIDE.md
    component-dependency-audit/
      GUIDE.md
      React-News-Webpart.json
      react-news.json
      SharePoint-News-Webpart.json
    core-components/
      GUIDE.md
    ui-component/
      GUIDE.md
  references/
    architecture-and-examples.md
    distribution.md
    implementation.md
    specification.md
    verification.md
  README.md
  SKILL.md
````

# Files

## File: components/agents/openai.yaml
````yaml
1: interface:
2:   display_name: Components
3:   short_description: For designing, building, auditing, documenting, and distributing accessible reusable UI components, component libraries, design-system primitives, and React/Tailwind UI implementations. Select the appropriate internal guide and examples for the task. Skills include specify, design, implement, review, document, and release reusable UI components and design-system primitives.
4:   icon_small: assets/icon.svg
5:   icon_large: assets/icon.svg
6: policy:
7:   allow_implicit_invocation: true
````

## File: components/assets/icon.svg
````xml
 1: <?xml version="1.0" encoding="UTF-8"?>
 2: <svg id="Layer_1" xmlns="http://www.w3.org/2000/svg" version="1.1" viewBox="0 0 375 375">
 3:   <!-- Generator: Adobe Illustrator 30.8.2, SVG Export Plug-In . SVG Version: 2.1.4 Build 7)  -->
 4:   <defs>
 5:     <style>
 6:       .st0 {
 7:         fill: #faca78;
 8:       }
 9: 
10:       .st1 {
11:         fill: #e05047;
12:       }
13:     </style>
14:   </defs>
15:   <rect class="st0" width="375" height="375" rx="60" ry="60"/>
16:   <g>
17:     <path class="st1" d="M77,187.5v111.3h221V76.2H77v111.3ZM270.1,201.5v69.4H104.9v-138.8h165.2v69.4Z"/>
18:     <path class="st1" d="M173.5,173.2v14h27.9l-.2-13.8-.2-13.7-13.7-.2-13.8-.2v14Z"/>
19:     <path class="st1" d="M215,173.2v14h27.9l-.2-13.8-.2-13.7-13.7-.2-13.8-.2v14Z"/>
20:     <path class="st1" d="M132.1,229v14h27.9v-27.9h-27.9v14Z"/>
21:     <path class="st1" d="M173.5,229v14h27.9v-27.9h-27.9v14Z"/>
22:   </g>
23: </svg>
````

## File: components/examples/ui/accordion.tsx
````typescript
 1: import * as React from "react"
 2: import * as AccordionPrimitive from "@radix-ui/react-accordion"
 3: import { ChevronDown } from "lucide-react"
 4: 
 5: import { cn } from "@/lib/utils"
 6: 
 7: const Accordion = AccordionPrimitive.Root
 8: 
 9: const AccordionItem = React.forwardRef<
10:   React.ElementRef<typeof AccordionPrimitive.Item>,
11:   React.ComponentPropsWithoutRef<typeof AccordionPrimitive.Item>
12: >(({ className, ...props }, ref) => (
13:   <AccordionPrimitive.Item
14:     ref={ref}
15:     className={cn("border-b", className)}
16:     {...props}
17:   />
18: ))
19: AccordionItem.displayName = "AccordionItem"
20: 
21: const AccordionTrigger = React.forwardRef<
22:   React.ElementRef<typeof AccordionPrimitive.Trigger>,
23:   React.ComponentPropsWithoutRef<typeof AccordionPrimitive.Trigger>
24: >(({ className, children, ...props }, ref) => (
25:   <AccordionPrimitive.Header className="flex">
26:     <AccordionPrimitive.Trigger
27:       ref={ref}
28:       className={cn(
29:         "flex flex-1 items-center justify-between py-4 text-sm font-medium transition-all hover:underline text-left [&[data-state=open]>svg]:rotate-180",
30:         className
31:       )}
32:       {...props}
33:     >
34:       {children}
35:       <ChevronDown className="h-4 w-4 shrink-0 text-muted-foreground transition-transform duration-200" />
36:     </AccordionPrimitive.Trigger>
37:   </AccordionPrimitive.Header>
38: ))
39: AccordionTrigger.displayName = AccordionPrimitive.Trigger.displayName
40: 
41: const AccordionContent = React.forwardRef<
42:   React.ElementRef<typeof AccordionPrimitive.Content>,
43:   React.ComponentPropsWithoutRef<typeof AccordionPrimitive.Content>
44: >(({ className, children, ...props }, ref) => (
45:   <AccordionPrimitive.Content
46:     ref={ref}
47:     className="overflow-hidden text-sm data-[state=closed]:animate-accordion-up data-[state=open]:animate-accordion-down"
48:     {...props}
49:   >
50:     <div className={cn("pb-4 pt-0", className)}>{children}</div>
51:   </AccordionPrimitive.Content>
52: ))
53: AccordionContent.displayName = AccordionPrimitive.Content.displayName
54: 
55: export { Accordion, AccordionItem, AccordionTrigger, AccordionContent }
````

## File: components/examples/ui/alert.tsx
````typescript
 1: import * as React from "react"
 2: import { cva, type VariantProps } from "class-variance-authority"
 3: 
 4: import { cn } from "@/lib/utils"
 5: 
 6: const alertVariants = cva(
 7:   "relative w-full rounded-lg border px-4 py-3 text-sm [&>svg+div]:translate-y-[-3px] [&>svg]:absolute [&>svg]:left-4 [&>svg]:top-4 [&>svg]:text-foreground [&>svg~*]:pl-7",
 8:   {
 9:     variants: {
10:       variant: {
11:         default: "bg-background text-foreground",
12:         destructive:
13:           "border-destructive/50 text-destructive dark:border-destructive [&>svg]:text-destructive",
14:       },
15:     },
16:     defaultVariants: {
17:       variant: "default",
18:     },
19:   }
20: )
21: 
22: const Alert = React.forwardRef<
23:   HTMLDivElement,
24:   React.HTMLAttributes<HTMLDivElement> & VariantProps<typeof alertVariants>
25: >(({ className, variant, ...props }, ref) => (
26:   <div
27:     ref={ref}
28:     role="alert"
29:     className={cn(alertVariants({ variant }), className)}
30:     {...props}
31:   />
32: ))
33: Alert.displayName = "Alert"
34: 
35: const AlertTitle = React.forwardRef<
36:   HTMLParagraphElement,
37:   React.HTMLAttributes<HTMLHeadingElement>
38: >(({ className, ...props }, ref) => (
39:   <h5
40:     ref={ref}
41:     className={cn("mb-1 font-medium leading-none tracking-tight", className)}
42:     {...props}
43:   />
44: ))
45: AlertTitle.displayName = "AlertTitle"
46: 
47: const AlertDescription = React.forwardRef<
48:   HTMLParagraphElement,
49:   React.HTMLAttributes<HTMLParagraphElement>
50: >(({ className, ...props }, ref) => (
51:   <div
52:     ref={ref}
53:     className={cn("text-sm [&_p]:leading-relaxed", className)}
54:     {...props}
55:   />
56: ))
57: AlertDescription.displayName = "AlertDescription"
58: 
59: export { Alert, AlertTitle, AlertDescription }
````

## File: components/examples/ui/aspect-ratio.tsx
````typescript
1: import * as AspectRatioPrimitive from "@radix-ui/react-aspect-ratio"
2: 
3: const AspectRatio = AspectRatioPrimitive.Root
4: 
5: export { AspectRatio }
````

## File: components/examples/ui/avatar.tsx
````typescript
 1: import * as React from "react"
 2: import * as AvatarPrimitive from "@radix-ui/react-avatar"
 3: 
 4: import { cn } from "@/lib/utils"
 5: 
 6: const Avatar = React.forwardRef<
 7:   React.ElementRef<typeof AvatarPrimitive.Root>,
 8:   React.ComponentPropsWithoutRef<typeof AvatarPrimitive.Root>
 9: >(({ className, ...props }, ref) => (
10:   <AvatarPrimitive.Root
11:     ref={ref}
12:     className={cn(
13:       "relative flex h-10 w-10 shrink-0 overflow-hidden rounded-full",
14:       className
15:     )}
16:     {...props}
17:   />
18: ))
19: Avatar.displayName = AvatarPrimitive.Root.displayName
20: 
21: const AvatarImage = React.forwardRef<
22:   React.ElementRef<typeof AvatarPrimitive.Image>,
23:   React.ComponentPropsWithoutRef<typeof AvatarPrimitive.Image>
24: >(({ className, ...props }, ref) => (
25:   <AvatarPrimitive.Image
26:     ref={ref}
27:     className={cn("aspect-square h-full w-full", className)}
28:     {...props}
29:   />
30: ))
31: AvatarImage.displayName = AvatarPrimitive.Image.displayName
32: 
33: const AvatarFallback = React.forwardRef<
34:   React.ElementRef<typeof AvatarPrimitive.Fallback>,
35:   React.ComponentPropsWithoutRef<typeof AvatarPrimitive.Fallback>
36: >(({ className, ...props }, ref) => (
37:   <AvatarPrimitive.Fallback
38:     ref={ref}
39:     className={cn(
40:       "flex h-full w-full items-center justify-center rounded-full bg-muted",
41:       className
42:     )}
43:     {...props}
44:   />
45: ))
46: AvatarFallback.displayName = AvatarPrimitive.Fallback.displayName
47: 
48: export { Avatar, AvatarImage, AvatarFallback }
````

## File: components/examples/ui/badge.tsx
````typescript
 1: import * as React from "react"
 2: import { cva, type VariantProps } from "class-variance-authority"
 3: 
 4: import { cn } from "@/lib/utils"
 5: 
 6: const badgeVariants = cva(
 7:   "inline-flex items-center rounded-md border px-2.5 py-0.5 text-xs font-semibold transition-colors focus:outline-none focus:ring-2 focus:ring-ring focus:ring-offset-2",
 8:   {
 9:     variants: {
10:       variant: {
11:         default:
12:           "border-transparent bg-primary text-primary-foreground shadow hover:bg-primary/80",
13:         secondary:
14:           "border-transparent bg-secondary text-secondary-foreground hover:bg-secondary/80",
15:         destructive:
16:           "border-transparent bg-destructive text-destructive-foreground shadow hover:bg-destructive/80",
17:         outline: "text-foreground",
18:       },
19:     },
20:     defaultVariants: {
21:       variant: "default",
22:     },
23:   }
24: )
25: 
26: export interface BadgeProps
27:   extends React.HTMLAttributes<HTMLDivElement>,
28:     VariantProps<typeof badgeVariants> {}
29: 
30: function Badge({ className, variant, ...props }: BadgeProps) {
31:   return (
32:     <div className={cn(badgeVariants({ variant }), className)} {...props} />
33:   )
34: }
35: 
36: export { Badge, badgeVariants }
````

## File: components/examples/ui/breadcrumb.tsx
````typescript
  1: import * as React from "react"
  2: import { Slot } from "@radix-ui/react-slot"
  3: import { ChevronRight, MoreHorizontal } from "lucide-react"
  4: 
  5: import { cn } from "@/lib/utils"
  6: 
  7: const Breadcrumb = React.forwardRef<
  8:   HTMLElement,
  9:   React.ComponentPropsWithoutRef<"nav"> & {
 10:     separator?: React.ReactNode
 11:   }
 12: >(({ ...props }, ref) => <nav ref={ref} aria-label="breadcrumb" {...props} />)
 13: Breadcrumb.displayName = "Breadcrumb"
 14: 
 15: const BreadcrumbList = React.forwardRef<
 16:   HTMLOListElement,
 17:   React.ComponentPropsWithoutRef<"ol">
 18: >(({ className, ...props }, ref) => (
 19:   <ol
 20:     ref={ref}
 21:     className={cn(
 22:       "flex flex-wrap items-center gap-1.5 break-words text-sm text-muted-foreground sm:gap-2.5",
 23:       className
 24:     )}
 25:     {...props}
 26:   />
 27: ))
 28: BreadcrumbList.displayName = "BreadcrumbList"
 29: 
 30: const BreadcrumbItem = React.forwardRef<
 31:   HTMLLIElement,
 32:   React.ComponentPropsWithoutRef<"li">
 33: >(({ className, ...props }, ref) => (
 34:   <li
 35:     ref={ref}
 36:     className={cn("inline-flex items-center gap-1.5", className)}
 37:     {...props}
 38:   />
 39: ))
 40: BreadcrumbItem.displayName = "BreadcrumbItem"
 41: 
 42: const BreadcrumbLink = React.forwardRef<
 43:   HTMLAnchorElement,
 44:   React.ComponentPropsWithoutRef<"a"> & {
 45:     asChild?: boolean
 46:   }
 47: >(({ asChild, className, ...props }, ref) => {
 48:   const Comp = asChild ? Slot : "a"
 49: 
 50:   return (
 51:     <Comp
 52:       ref={ref}
 53:       className={cn("transition-colors hover:text-foreground", className)}
 54:       {...props}
 55:     />
 56:   )
 57: })
 58: BreadcrumbLink.displayName = "BreadcrumbLink"
 59: 
 60: const BreadcrumbPage = React.forwardRef<
 61:   HTMLSpanElement,
 62:   React.ComponentPropsWithoutRef<"span">
 63: >(({ className, ...props }, ref) => (
 64:   <span
 65:     ref={ref}
 66:     role="link"
 67:     aria-disabled="true"
 68:     aria-current="page"
 69:     className={cn("font-normal text-foreground", className)}
 70:     {...props}
 71:   />
 72: ))
 73: BreadcrumbPage.displayName = "BreadcrumbPage"
 74: 
 75: const BreadcrumbSeparator = ({
 76:   children,
 77:   className,
 78:   ...props
 79: }: React.ComponentProps<"li">) => (
 80:   <li
 81:     role="presentation"
 82:     aria-hidden="true"
 83:     className={cn("[&>svg]:w-3.5 [&>svg]:h-3.5", className)}
 84:     {...props}
 85:   >
 86:     {children ?? <ChevronRight />}
 87:   </li>
 88: )
 89: BreadcrumbSeparator.displayName = "BreadcrumbSeparator"
 90: 
 91: const BreadcrumbEllipsis = ({
 92:   className,
 93:   ...props
 94: }: React.ComponentProps<"span">) => (
 95:   <span
 96:     role="presentation"
 97:     aria-hidden="true"
 98:     className={cn("flex h-9 w-9 items-center justify-center", className)}
 99:     {...props}
100:   >
101:     <MoreHorizontal className="h-4 w-4" />
102:     <span className="sr-only">More</span>
103:   </span>
104: )
105: BreadcrumbEllipsis.displayName = "BreadcrumbElipssis"
106: 
107: export {
108:   Breadcrumb,
109:   BreadcrumbList,
110:   BreadcrumbItem,
111:   BreadcrumbLink,
112:   BreadcrumbPage,
113:   BreadcrumbSeparator,
114:   BreadcrumbEllipsis,
115: }
````

## File: components/examples/ui/button.tsx
````typescript
 1: import * as React from "react"
 2: import { Slot } from "@radix-ui/react-slot"
 3: import { cva, type VariantProps } from "class-variance-authority"
 4: 
 5: import { cn } from "@/lib/utils"
 6: 
 7: const buttonVariants = cva(
 8:   "inline-flex items-center justify-center gap-2 whitespace-nowrap rounded-md text-sm font-medium transition-colors focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-ring disabled:pointer-events-none disabled:opacity-50 [&_svg]:pointer-events-none [&_svg]:size-4 [&_svg]:shrink-0",
 9:   {
10:     variants: {
11:       variant: {
12:         default:
13:           "bg-primary text-primary-foreground shadow hover:bg-primary/90",
14:         destructive:
15:           "bg-destructive text-destructive-foreground shadow-sm hover:bg-destructive/90",
16:         outline:
17:           "border border-input bg-background shadow-sm hover:bg-accent hover:text-accent-foreground",
18:         secondary:
19:           "bg-secondary text-secondary-foreground shadow-sm hover:bg-secondary/80",
20:         ghost: "hover:bg-accent hover:text-accent-foreground",
21:         link: "text-primary underline-offset-4 hover:underline",
22:       },
23:       size: {
24:         default: "h-9 px-4 py-2",
25:         sm: "h-8 rounded-md px-3 text-xs",
26:         lg: "h-10 rounded-md px-8",
27:         icon: "h-9 w-9",
28:       },
29:     },
30:     defaultVariants: {
31:       variant: "default",
32:       size: "default",
33:     },
34:   }
35: )
36: 
37: export interface ButtonProps
38:   extends React.ButtonHTMLAttributes<HTMLButtonElement>,
39:     VariantProps<typeof buttonVariants> {
40:   asChild?: boolean
41: }
42: 
43: const Button = React.forwardRef<HTMLButtonElement, ButtonProps>(
44:   ({ className, variant, size, asChild = false, ...props }, ref) => {
45:     const Comp = asChild ? Slot : "button"
46:     return (
47:       <Comp
48:         className={cn(buttonVariants({ variant, size, className }))}
49:         ref={ref}
50:         {...props}
51:       />
52:     )
53:   }
54: )
55: Button.displayName = "Button"
56: 
57: export { Button, buttonVariants }
````

## File: components/examples/ui/calendar.tsx
````typescript
  1: import * as React from "react"
  2: import {
  3:   ChevronDownIcon,
  4:   ChevronLeftIcon,
  5:   ChevronRightIcon,
  6: } from "lucide-react"
  7: import { DayButton, DayPicker, getDefaultClassNames } from "react-day-picker"
  8: 
  9: import { cn } from "@/lib/utils"
 10: import { Button, buttonVariants } from "@/components/ui/button"
 11: 
 12: function Calendar({
 13:   className,
 14:   classNames,
 15:   showOutsideDays = true,
 16:   captionLayout = "label",
 17:   buttonVariant = "ghost",
 18:   formatters,
 19:   components,
 20:   ...props
 21: }: React.ComponentProps<typeof DayPicker> & {
 22:   buttonVariant?: React.ComponentProps<typeof Button>["variant"]
 23: }) {
 24:   const defaultClassNames = getDefaultClassNames()
 25: 
 26:   return (
 27:     <DayPicker
 28:       showOutsideDays={showOutsideDays}
 29:       className={cn(
 30:         "bg-background group/calendar p-3 [--cell-size:2rem] [[data-slot=card-content]_&]:bg-transparent [[data-slot=popover-content]_&]:bg-transparent",
 31:         String.raw`rtl:**:[.rdp-button\_next>svg]:rotate-180`,
 32:         String.raw`rtl:**:[.rdp-button\_previous>svg]:rotate-180`,
 33:         className
 34:       )}
 35:       captionLayout={captionLayout}
 36:       formatters={{
 37:         formatMonthDropdown: (date) =>
 38:           date.toLocaleString("default", { month: "short" }),
 39:         ...formatters,
 40:       }}
 41:       classNames={{
 42:         root: cn("w-fit", defaultClassNames.root),
 43:         months: cn(
 44:           "relative flex flex-col gap-4 md:flex-row",
 45:           defaultClassNames.months
 46:         ),
 47:         month: cn("flex w-full flex-col gap-4", defaultClassNames.month),
 48:         nav: cn(
 49:           "absolute inset-x-0 top-0 flex w-full items-center justify-between gap-1",
 50:           defaultClassNames.nav
 51:         ),
 52:         button_previous: cn(
 53:           buttonVariants({ variant: buttonVariant }),
 54:           "h-[--cell-size] w-[--cell-size] select-none p-0 aria-disabled:opacity-50",
 55:           defaultClassNames.button_previous
 56:         ),
 57:         button_next: cn(
 58:           buttonVariants({ variant: buttonVariant }),
 59:           "h-[--cell-size] w-[--cell-size] select-none p-0 aria-disabled:opacity-50",
 60:           defaultClassNames.button_next
 61:         ),
 62:         month_caption: cn(
 63:           "flex h-[--cell-size] w-full items-center justify-center px-[--cell-size]",
 64:           defaultClassNames.month_caption
 65:         ),
 66:         dropdowns: cn(
 67:           "flex h-[--cell-size] w-full items-center justify-center gap-1.5 text-sm font-medium",
 68:           defaultClassNames.dropdowns
 69:         ),
 70:         dropdown_root: cn(
 71:           "has-focus:border-ring border-input shadow-xs has-focus:ring-ring/50 has-focus:ring-[3px] relative rounded-md border",
 72:           defaultClassNames.dropdown_root
 73:         ),
 74:         dropdown: cn(
 75:           "bg-popover absolute inset-0 opacity-0",
 76:           defaultClassNames.dropdown
 77:         ),
 78:         caption_label: cn(
 79:           "select-none font-medium",
 80:           captionLayout === "label"
 81:             ? "text-sm"
 82:             : "[&>svg]:text-muted-foreground flex h-8 items-center gap-1 rounded-md pl-2 pr-1 text-sm [&>svg]:size-3.5",
 83:           defaultClassNames.caption_label
 84:         ),
 85:         table: "w-full border-collapse",
 86:         weekdays: cn("flex", defaultClassNames.weekdays),
 87:         weekday: cn(
 88:           "text-muted-foreground flex-1 select-none rounded-md text-[0.8rem] font-normal",
 89:           defaultClassNames.weekday
 90:         ),
 91:         week: cn("mt-2 flex w-full", defaultClassNames.week),
 92:         week_number_header: cn(
 93:           "w-[--cell-size] select-none",
 94:           defaultClassNames.week_number_header
 95:         ),
 96:         week_number: cn(
 97:           "text-muted-foreground select-none text-[0.8rem]",
 98:           defaultClassNames.week_number
 99:         ),
100:         day: cn(
101:           "group/day relative aspect-square h-full w-full select-none p-0 text-center [&:first-child[data-selected=true]_button]:rounded-l-md [&:last-child[data-selected=true]_button]:rounded-r-md",
102:           defaultClassNames.day
103:         ),
104:         range_start: cn(
105:           "bg-accent rounded-l-md",
106:           defaultClassNames.range_start
107:         ),
108:         range_middle: cn("rounded-none", defaultClassNames.range_middle),
109:         range_end: cn("bg-accent rounded-r-md", defaultClassNames.range_end),
110:         today: cn(
111:           "bg-accent text-accent-foreground rounded-md data-[selected=true]:rounded-none",
112:           defaultClassNames.today
113:         ),
114:         outside: cn(
115:           "text-muted-foreground aria-selected:text-muted-foreground",
116:           defaultClassNames.outside
117:         ),
118:         disabled: cn(
119:           "text-muted-foreground opacity-50",
120:           defaultClassNames.disabled
121:         ),
122:         hidden: cn("invisible", defaultClassNames.hidden),
123:         ...classNames,
124:       }}
125:       components={{
126:         Root: ({ className, rootRef, ...props }) => {
127:           return (
128:             <div
129:               data-slot="calendar"
130:               ref={rootRef}
131:               className={cn(className)}
132:               {...props}
133:             />
134:           )
135:         },
136:         Chevron: ({ className, orientation, ...props }) => {
137:           if (orientation === "left") {
138:             return (
139:               <ChevronLeftIcon className={cn("size-4", className)} {...props} />
140:             )
141:           }
142: 
143:           if (orientation === "right") {
144:             return (
145:               <ChevronRightIcon
146:                 className={cn("size-4", className)}
147:                 {...props}
148:               />
149:             )
150:           }
151: 
152:           return (
153:             <ChevronDownIcon className={cn("size-4", className)} {...props} />
154:           )
155:         },
156:         DayButton: CalendarDayButton,
157:         WeekNumber: ({ children, ...props }) => {
158:           return (
159:             <td {...props}>
160:               <div className="flex size-[--cell-size] items-center justify-center text-center">
161:                 {children}
162:               </div>
163:             </td>
164:           )
165:         },
166:         ...components,
167:       }}
168:       {...props}
169:     />
170:   )
171: }
172: 
173: function CalendarDayButton({
174:   className,
175:   day,
176:   modifiers,
177:   ...props
178: }: React.ComponentProps<typeof DayButton>) {
179:   const defaultClassNames = getDefaultClassNames()
180: 
181:   const ref = React.useRef<HTMLButtonElement>(null)
182:   React.useEffect(() => {
183:     if (modifiers.focused) ref.current?.focus()
184:   }, [modifiers.focused])
185: 
186:   return (
187:     <Button
188:       ref={ref}
189:       variant="ghost"
190:       size="icon"
191:       data-day={day.date.toLocaleDateString()}
192:       data-selected-single={
193:         modifiers.selected &&
194:         !modifiers.range_start &&
195:         !modifiers.range_end &&
196:         !modifiers.range_middle
197:       }
198:       data-range-start={modifiers.range_start}
199:       data-range-end={modifiers.range_end}
200:       data-range-middle={modifiers.range_middle}
201:       className={cn(
202:         "data-[selected-single=true]:bg-primary data-[selected-single=true]:text-primary-foreground data-[range-middle=true]:bg-accent data-[range-middle=true]:text-accent-foreground data-[range-start=true]:bg-primary data-[range-start=true]:text-primary-foreground data-[range-end=true]:bg-primary data-[range-end=true]:text-primary-foreground group-data-[focused=true]/day:border-ring group-data-[focused=true]/day:ring-ring/50 flex aspect-square h-auto w-full min-w-[--cell-size] flex-col gap-1 font-normal leading-none data-[range-end=true]:rounded-md data-[range-middle=true]:rounded-none data-[range-start=true]:rounded-md group-data-[focused=true]/day:relative group-data-[focused=true]/day:z-10 group-data-[focused=true]/day:ring-[3px] [&>span]:text-xs [&>span]:opacity-70",
203:         defaultClassNames.day,
204:         className
205:       )}
206:       {...props}
207:     />
208:   )
209: }
210: 
211: export { Calendar, CalendarDayButton }
````

## File: components/examples/ui/card.tsx
````typescript
 1: import * as React from "react"
 2: 
 3: import { cn } from "@/lib/utils"
 4: 
 5: const Card = React.forwardRef<
 6:   HTMLDivElement,
 7:   React.HTMLAttributes<HTMLDivElement>
 8: >(({ className, ...props }, ref) => (
 9:   <div
10:     ref={ref}
11:     className={cn(
12:       "rounded-xl border bg-card text-card-foreground shadow",
13:       className
14:     )}
15:     {...props}
16:   />
17: ))
18: Card.displayName = "Card"
19: 
20: const CardHeader = React.forwardRef<
21:   HTMLDivElement,
22:   React.HTMLAttributes<HTMLDivElement>
23: >(({ className, ...props }, ref) => (
24:   <div
25:     ref={ref}
26:     className={cn("flex flex-col space-y-1.5 p-6", className)}
27:     {...props}
28:   />
29: ))
30: CardHeader.displayName = "CardHeader"
31: 
32: const CardTitle = React.forwardRef<
33:   HTMLDivElement,
34:   React.HTMLAttributes<HTMLDivElement>
35: >(({ className, ...props }, ref) => (
36:   <div
37:     ref={ref}
38:     className={cn("font-semibold leading-none tracking-tight", className)}
39:     {...props}
40:   />
41: ))
42: CardTitle.displayName = "CardTitle"
43: 
44: const CardDescription = React.forwardRef<
45:   HTMLDivElement,
46:   React.HTMLAttributes<HTMLDivElement>
47: >(({ className, ...props }, ref) => (
48:   <div
49:     ref={ref}
50:     className={cn("text-sm text-muted-foreground", className)}
51:     {...props}
52:   />
53: ))
54: CardDescription.displayName = "CardDescription"
55: 
56: const CardContent = React.forwardRef<
57:   HTMLDivElement,
58:   React.HTMLAttributes<HTMLDivElement>
59: >(({ className, ...props }, ref) => (
60:   <div ref={ref} className={cn("p-6 pt-0", className)} {...props} />
61: ))
62: CardContent.displayName = "CardContent"
63: 
64: const CardFooter = React.forwardRef<
65:   HTMLDivElement,
66:   React.HTMLAttributes<HTMLDivElement>
67: >(({ className, ...props }, ref) => (
68:   <div
69:     ref={ref}
70:     className={cn("flex items-center p-6 pt-0", className)}
71:     {...props}
72:   />
73: ))
74: CardFooter.displayName = "CardFooter"
75: 
76: export { Card, CardHeader, CardFooter, CardTitle, CardDescription, CardContent }
````

## File: components/examples/ui/carousel.tsx
````typescript
  1: "use client"
  2: 
  3: import * as React from "react"
  4: import useEmblaCarousel, {
  5:   type UseEmblaCarouselType,
  6: } from "embla-carousel-react"
  7: import { ArrowLeft, ArrowRight } from "lucide-react"
  8: 
  9: import { cn } from "@/lib/utils"
 10: import { Button } from "@/components/ui/button"
 11: 
 12: type CarouselApi = UseEmblaCarouselType[1]
 13: type UseCarouselParameters = Parameters<typeof useEmblaCarousel>
 14: type CarouselOptions = UseCarouselParameters[0]
 15: type CarouselPlugin = UseCarouselParameters[1]
 16: 
 17: type CarouselProps = {
 18:   opts?: CarouselOptions
 19:   plugins?: CarouselPlugin
 20:   orientation?: "horizontal" | "vertical"
 21:   setApi?: (api: CarouselApi) => void
 22: }
 23: 
 24: type CarouselContextProps = {
 25:   carouselRef: ReturnType<typeof useEmblaCarousel>[0]
 26:   api: ReturnType<typeof useEmblaCarousel>[1]
 27:   scrollPrev: () => void
 28:   scrollNext: () => void
 29:   canScrollPrev: boolean
 30:   canScrollNext: boolean
 31: } & CarouselProps
 32: 
 33: const CarouselContext = React.createContext<CarouselContextProps | null>(null)
 34: 
 35: function useCarousel() {
 36:   const context = React.useContext(CarouselContext)
 37: 
 38:   if (!context) {
 39:     throw new Error("useCarousel must be used within a <Carousel />")
 40:   }
 41: 
 42:   return context
 43: }
 44: 
 45: const Carousel = React.forwardRef<
 46:   HTMLDivElement,
 47:   React.HTMLAttributes<HTMLDivElement> & CarouselProps
 48: >(
 49:   (
 50:     {
 51:       orientation = "horizontal",
 52:       opts,
 53:       setApi,
 54:       plugins,
 55:       className,
 56:       children,
 57:       ...props
 58:     },
 59:     ref
 60:   ) => {
 61:     const [carouselRef, api] = useEmblaCarousel(
 62:       {
 63:         ...opts,
 64:         axis: orientation === "horizontal" ? "x" : "y",
 65:       },
 66:       plugins
 67:     )
 68:     const [canScrollPrev, setCanScrollPrev] = React.useState(false)
 69:     const [canScrollNext, setCanScrollNext] = React.useState(false)
 70: 
 71:     const onSelect = React.useCallback((api: CarouselApi) => {
 72:       if (!api) {
 73:         return
 74:       }
 75: 
 76:       setCanScrollPrev(api.canScrollPrev())
 77:       setCanScrollNext(api.canScrollNext())
 78:     }, [])
 79: 
 80:     const scrollPrev = React.useCallback(() => {
 81:       api?.scrollPrev()
 82:     }, [api])
 83: 
 84:     const scrollNext = React.useCallback(() => {
 85:       api?.scrollNext()
 86:     }, [api])
 87: 
 88:     const handleKeyDown = React.useCallback(
 89:       (event: React.KeyboardEvent<HTMLDivElement>) => {
 90:         if (event.key === "ArrowLeft") {
 91:           event.preventDefault()
 92:           scrollPrev()
 93:         } else if (event.key === "ArrowRight") {
 94:           event.preventDefault()
 95:           scrollNext()
 96:         }
 97:       },
 98:       [scrollPrev, scrollNext]
 99:     )
100: 
101:     React.useEffect(() => {
102:       if (!api || !setApi) {
103:         return
104:       }
105: 
106:       setApi(api)
107:     }, [api, setApi])
108: 
109:     React.useEffect(() => {
110:       if (!api) {
111:         return
112:       }
113: 
114:       onSelect(api)
115:       api.on("reInit", onSelect)
116:       api.on("select", onSelect)
117: 
118:       return () => {
119:         api?.off("select", onSelect)
120:       }
121:     }, [api, onSelect])
122: 
123:     return (
124:       <CarouselContext.Provider
125:         value={{
126:           carouselRef,
127:           api: api,
128:           opts,
129:           orientation:
130:             orientation || (opts?.axis === "y" ? "vertical" : "horizontal"),
131:           scrollPrev,
132:           scrollNext,
133:           canScrollPrev,
134:           canScrollNext,
135:         }}
136:       >
137:         <div
138:           ref={ref}
139:           onKeyDownCapture={handleKeyDown}
140:           className={cn("relative", className)}
141:           role="region"
142:           aria-roledescription="carousel"
143:           {...props}
144:         >
145:           {children}
146:         </div>
147:       </CarouselContext.Provider>
148:     )
149:   }
150: )
151: Carousel.displayName = "Carousel"
152: 
153: const CarouselContent = React.forwardRef<
154:   HTMLDivElement,
155:   React.HTMLAttributes<HTMLDivElement>
156: >(({ className, ...props }, ref) => {
157:   const { carouselRef, orientation } = useCarousel()
158: 
159:   return (
160:     <div ref={carouselRef} className="overflow-hidden">
161:       <div
162:         ref={ref}
163:         className={cn(
164:           "flex",
165:           orientation === "horizontal" ? "-ml-4" : "-mt-4 flex-col",
166:           className
167:         )}
168:         {...props}
169:       />
170:     </div>
171:   )
172: })
173: CarouselContent.displayName = "CarouselContent"
174: 
175: const CarouselItem = React.forwardRef<
176:   HTMLDivElement,
177:   React.HTMLAttributes<HTMLDivElement>
178: >(({ className, ...props }, ref) => {
179:   const { orientation } = useCarousel()
180: 
181:   return (
182:     <div
183:       ref={ref}
184:       role="group"
185:       aria-roledescription="slide"
186:       className={cn(
187:         "min-w-0 shrink-0 grow-0 basis-full",
188:         orientation === "horizontal" ? "pl-4" : "pt-4",
189:         className
190:       )}
191:       {...props}
192:     />
193:   )
194: })
195: CarouselItem.displayName = "CarouselItem"
196: 
197: const CarouselPrevious = React.forwardRef<
198:   HTMLButtonElement,
199:   React.ComponentProps<typeof Button>
200: >(({ className, variant = "outline", size = "icon", ...props }, ref) => {
201:   const { orientation, scrollPrev, canScrollPrev } = useCarousel()
202: 
203:   return (
204:     <Button
205:       ref={ref}
206:       variant={variant}
207:       size={size}
208:       className={cn(
209:         "absolute  h-8 w-8 rounded-full",
210:         orientation === "horizontal"
211:           ? "-left-12 top-1/2 -translate-y-1/2"
212:           : "-top-12 left-1/2 -translate-x-1/2 rotate-90",
213:         className
214:       )}
215:       disabled={!canScrollPrev}
216:       onClick={scrollPrev}
217:       {...props}
218:     >
219:       <ArrowLeft className="h-4 w-4" />
220:       <span className="sr-only">Previous slide</span>
221:     </Button>
222:   )
223: })
224: CarouselPrevious.displayName = "CarouselPrevious"
225: 
226: const CarouselNext = React.forwardRef<
227:   HTMLButtonElement,
228:   React.ComponentProps<typeof Button>
229: >(({ className, variant = "outline", size = "icon", ...props }, ref) => {
230:   const { orientation, scrollNext, canScrollNext } = useCarousel()
231: 
232:   return (
233:     <Button
234:       ref={ref}
235:       variant={variant}
236:       size={size}
237:       className={cn(
238:         "absolute h-8 w-8 rounded-full",
239:         orientation === "horizontal"
240:           ? "-right-12 top-1/2 -translate-y-1/2"
241:           : "-bottom-12 left-1/2 -translate-x-1/2 rotate-90",
242:         className
243:       )}
244:       disabled={!canScrollNext}
245:       onClick={scrollNext}
246:       {...props}
247:     >
248:       <ArrowRight className="h-4 w-4" />
249:       <span className="sr-only">Next slide</span>
250:     </Button>
251:   )
252: })
253: CarouselNext.displayName = "CarouselNext"
254: 
255: export {
256:   type CarouselApi,
257:   Carousel,
258:   CarouselContent,
259:   CarouselItem,
260:   CarouselPrevious,
261:   CarouselNext,
262: }
````

## File: components/examples/ui/checkbox.tsx
````typescript
 1: "use client"
 2: 
 3: import * as React from "react"
 4: import * as CheckboxPrimitive from "@radix-ui/react-checkbox"
 5: import { Check } from "lucide-react"
 6: 
 7: import { cn } from "@/lib/utils"
 8: 
 9: const Checkbox = React.forwardRef<
10:   React.ElementRef<typeof CheckboxPrimitive.Root>,
11:   React.ComponentPropsWithoutRef<typeof CheckboxPrimitive.Root>
12: >(({ className, ...props }, ref) => (
13:   <CheckboxPrimitive.Root
14:     ref={ref}
15:     className={cn(
16:       "peer h-4 w-4 shrink-0 rounded-sm border border-primary shadow focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-ring disabled:cursor-not-allowed disabled:opacity-50 data-[state=checked]:bg-primary data-[state=checked]:text-primary-foreground",
17:       className
18:     )}
19:     {...props}
20:   >
21:     <CheckboxPrimitive.Indicator
22:       className={cn("flex items-center justify-center text-current")}
23:     >
24:       <Check className="h-4 w-4" />
25:     </CheckboxPrimitive.Indicator>
26:   </CheckboxPrimitive.Root>
27: ))
28: Checkbox.displayName = CheckboxPrimitive.Root.displayName
29: 
30: export { Checkbox }
````

## File: components/examples/ui/collapsible.tsx
````typescript
1: import * as CollapsiblePrimitive from "@radix-ui/react-collapsible"
2: 
3: const Collapsible = CollapsiblePrimitive.Root
4: 
5: const CollapsibleTrigger = CollapsiblePrimitive.CollapsibleTrigger
6: 
7: const CollapsibleContent = CollapsiblePrimitive.CollapsibleContent
8: 
9: export { Collapsible, CollapsibleTrigger, CollapsibleContent }
````

## File: components/examples/ui/command.tsx
````typescript
  1: "use client"
  2: 
  3: import * as React from "react"
  4: import { type DialogProps } from "@radix-ui/react-dialog"
  5: import { Command as CommandPrimitive } from "cmdk"
  6: import { Search } from "lucide-react"
  7: 
  8: import { cn } from "@/lib/utils"
  9: import { Dialog, DialogContent } from "@/components/ui/dialog"
 10: 
 11: const Command = React.forwardRef<
 12:   React.ElementRef<typeof CommandPrimitive>,
 13:   React.ComponentPropsWithoutRef<typeof CommandPrimitive>
 14: >(({ className, ...props }, ref) => (
 15:   <CommandPrimitive
 16:     ref={ref}
 17:     className={cn(
 18:       "flex h-full w-full flex-col overflow-hidden rounded-md bg-popover text-popover-foreground",
 19:       className
 20:     )}
 21:     {...props}
 22:   />
 23: ))
 24: Command.displayName = CommandPrimitive.displayName
 25: 
 26: const CommandDialog = ({ children, ...props }: DialogProps) => {
 27:   return (
 28:     <Dialog {...props}>
 29:       <DialogContent className="overflow-hidden p-0">
 30:         <Command className="[&_[cmdk-group-heading]]:px-2 [&_[cmdk-group-heading]]:font-medium [&_[cmdk-group-heading]]:text-muted-foreground [&_[cmdk-group]:not([hidden])_~[cmdk-group]]:pt-0 [&_[cmdk-group]]:px-2 [&_[cmdk-input-wrapper]_svg]:h-5 [&_[cmdk-input-wrapper]_svg]:w-5 [&_[cmdk-input]]:h-12 [&_[cmdk-item]]:px-2 [&_[cmdk-item]]:py-3 [&_[cmdk-item]_svg]:h-5 [&_[cmdk-item]_svg]:w-5">
 31:           {children}
 32:         </Command>
 33:       </DialogContent>
 34:     </Dialog>
 35:   )
 36: }
 37: 
 38: const CommandInput = React.forwardRef<
 39:   React.ElementRef<typeof CommandPrimitive.Input>,
 40:   React.ComponentPropsWithoutRef<typeof CommandPrimitive.Input>
 41: >(({ className, ...props }, ref) => (
 42:   <div className="flex items-center border-b px-3" cmdk-input-wrapper="">
 43:     <Search className="mr-2 h-4 w-4 shrink-0 opacity-50" />
 44:     <CommandPrimitive.Input
 45:       ref={ref}
 46:       className={cn(
 47:         "flex h-10 w-full rounded-md bg-transparent py-3 text-sm outline-none placeholder:text-muted-foreground disabled:cursor-not-allowed disabled:opacity-50",
 48:         className
 49:       )}
 50:       {...props}
 51:     />
 52:   </div>
 53: ))
 54: 
 55: CommandInput.displayName = CommandPrimitive.Input.displayName
 56: 
 57: const CommandList = React.forwardRef<
 58:   React.ElementRef<typeof CommandPrimitive.List>,
 59:   React.ComponentPropsWithoutRef<typeof CommandPrimitive.List>
 60: >(({ className, ...props }, ref) => (
 61:   <CommandPrimitive.List
 62:     ref={ref}
 63:     className={cn("max-h-[300px] overflow-y-auto overflow-x-hidden", className)}
 64:     {...props}
 65:   />
 66: ))
 67: 
 68: CommandList.displayName = CommandPrimitive.List.displayName
 69: 
 70: const CommandEmpty = React.forwardRef<
 71:   React.ElementRef<typeof CommandPrimitive.Empty>,
 72:   React.ComponentPropsWithoutRef<typeof CommandPrimitive.Empty>
 73: >((props, ref) => (
 74:   <CommandPrimitive.Empty
 75:     ref={ref}
 76:     className="py-6 text-center text-sm"
 77:     {...props}
 78:   />
 79: ))
 80: 
 81: CommandEmpty.displayName = CommandPrimitive.Empty.displayName
 82: 
 83: const CommandGroup = React.forwardRef<
 84:   React.ElementRef<typeof CommandPrimitive.Group>,
 85:   React.ComponentPropsWithoutRef<typeof CommandPrimitive.Group>
 86: >(({ className, ...props }, ref) => (
 87:   <CommandPrimitive.Group
 88:     ref={ref}
 89:     className={cn(
 90:       "overflow-hidden p-1 text-foreground [&_[cmdk-group-heading]]:px-2 [&_[cmdk-group-heading]]:py-1.5 [&_[cmdk-group-heading]]:text-xs [&_[cmdk-group-heading]]:font-medium [&_[cmdk-group-heading]]:text-muted-foreground",
 91:       className
 92:     )}
 93:     {...props}
 94:   />
 95: ))
 96: 
 97: CommandGroup.displayName = CommandPrimitive.Group.displayName
 98: 
 99: const CommandSeparator = React.forwardRef<
100:   React.ElementRef<typeof CommandPrimitive.Separator>,
101:   React.ComponentPropsWithoutRef<typeof CommandPrimitive.Separator>
102: >(({ className, ...props }, ref) => (
103:   <CommandPrimitive.Separator
104:     ref={ref}
105:     className={cn("-mx-1 h-px bg-border", className)}
106:     {...props}
107:   />
108: ))
109: CommandSeparator.displayName = CommandPrimitive.Separator.displayName
110: 
111: const CommandItem = React.forwardRef<
112:   React.ElementRef<typeof CommandPrimitive.Item>,
113:   React.ComponentPropsWithoutRef<typeof CommandPrimitive.Item>
114: >(({ className, ...props }, ref) => (
115:   <CommandPrimitive.Item
116:     ref={ref}
117:     className={cn(
118:       "relative flex cursor-default gap-2 select-none items-center rounded-sm px-2 py-1.5 text-sm outline-none data-[disabled=true]:pointer-events-none data-[selected=true]:bg-accent data-[selected=true]:text-accent-foreground data-[disabled=true]:opacity-50 [&_svg]:pointer-events-none [&_svg]:size-4 [&_svg]:shrink-0",
119:       className
120:     )}
121:     {...props}
122:   />
123: ))
124: 
125: CommandItem.displayName = CommandPrimitive.Item.displayName
126: 
127: const CommandShortcut = ({
128:   className,
129:   ...props
130: }: React.HTMLAttributes<HTMLSpanElement>) => {
131:   return (
132:     <span
133:       className={cn(
134:         "ml-auto text-xs tracking-widest text-muted-foreground",
135:         className
136:       )}
137:       {...props}
138:     />
139:   )
140: }
141: CommandShortcut.displayName = "CommandShortcut"
142: 
143: export {
144:   Command,
145:   CommandDialog,
146:   CommandInput,
147:   CommandList,
148:   CommandEmpty,
149:   CommandGroup,
150:   CommandItem,
151:   CommandShortcut,
152:   CommandSeparator,
153: }
````

## File: components/examples/ui/context-menu.tsx
````typescript
  1: "use client"
  2: 
  3: import * as React from "react"
  4: import * as ContextMenuPrimitive from "@radix-ui/react-context-menu"
  5: import { Check, ChevronRight, Circle } from "lucide-react"
  6: 
  7: import { cn } from "@/lib/utils"
  8: 
  9: const ContextMenu = ContextMenuPrimitive.Root
 10: 
 11: const ContextMenuTrigger = ContextMenuPrimitive.Trigger
 12: 
 13: const ContextMenuGroup = ContextMenuPrimitive.Group
 14: 
 15: const ContextMenuPortal = ContextMenuPrimitive.Portal
 16: 
 17: const ContextMenuSub = ContextMenuPrimitive.Sub
 18: 
 19: const ContextMenuRadioGroup = ContextMenuPrimitive.RadioGroup
 20: 
 21: const ContextMenuSubTrigger = React.forwardRef<
 22:   React.ElementRef<typeof ContextMenuPrimitive.SubTrigger>,
 23:   React.ComponentPropsWithoutRef<typeof ContextMenuPrimitive.SubTrigger> & {
 24:     inset?: boolean
 25:   }
 26: >(({ className, inset, children, ...props }, ref) => (
 27:   <ContextMenuPrimitive.SubTrigger
 28:     ref={ref}
 29:     className={cn(
 30:       "flex cursor-default select-none items-center rounded-sm px-2 py-1.5 text-sm outline-none focus:bg-accent focus:text-accent-foreground data-[state=open]:bg-accent data-[state=open]:text-accent-foreground",
 31:       inset && "pl-8",
 32:       className
 33:     )}
 34:     {...props}
 35:   >
 36:     {children}
 37:     <ChevronRight className="ml-auto h-4 w-4" />
 38:   </ContextMenuPrimitive.SubTrigger>
 39: ))
 40: ContextMenuSubTrigger.displayName = ContextMenuPrimitive.SubTrigger.displayName
 41: 
 42: const ContextMenuSubContent = React.forwardRef<
 43:   React.ElementRef<typeof ContextMenuPrimitive.SubContent>,
 44:   React.ComponentPropsWithoutRef<typeof ContextMenuPrimitive.SubContent>
 45: >(({ className, ...props }, ref) => (
 46:   <ContextMenuPrimitive.SubContent
 47:     ref={ref}
 48:     className={cn(
 49:       "z-50 min-w-[8rem] overflow-hidden rounded-md border bg-popover p-1 text-popover-foreground shadow-lg data-[state=open]:animate-in data-[state=closed]:animate-out data-[state=closed]:fade-out-0 data-[state=open]:fade-in-0 data-[state=closed]:zoom-out-95 data-[state=open]:zoom-in-95 data-[side=bottom]:slide-in-from-top-2 data-[side=left]:slide-in-from-right-2 data-[side=right]:slide-in-from-left-2 data-[side=top]:slide-in-from-bottom-2 origin-[--radix-context-menu-content-transform-origin]",
 50:       className
 51:     )}
 52:     {...props}
 53:   />
 54: ))
 55: ContextMenuSubContent.displayName = ContextMenuPrimitive.SubContent.displayName
 56: 
 57: const ContextMenuContent = React.forwardRef<
 58:   React.ElementRef<typeof ContextMenuPrimitive.Content>,
 59:   React.ComponentPropsWithoutRef<typeof ContextMenuPrimitive.Content>
 60: >(({ className, ...props }, ref) => (
 61:   <ContextMenuPrimitive.Portal>
 62:     <ContextMenuPrimitive.Content
 63:       ref={ref}
 64:       className={cn(
 65:         "z-50 max-h-[--radix-context-menu-content-available-height] min-w-[8rem] overflow-y-auto overflow-x-hidden rounded-md border bg-popover p-1 text-popover-foreground shadow-md data-[state=open]:animate-in data-[state=closed]:animate-out data-[state=closed]:fade-out-0 data-[state=open]:fade-in-0 data-[state=closed]:zoom-out-95 data-[state=open]:zoom-in-95 data-[side=bottom]:slide-in-from-top-2 data-[side=left]:slide-in-from-right-2 data-[side=right]:slide-in-from-left-2 data-[side=top]:slide-in-from-bottom-2 origin-[--radix-context-menu-content-transform-origin]",
 66:         className
 67:       )}
 68:       {...props}
 69:     />
 70:   </ContextMenuPrimitive.Portal>
 71: ))
 72: ContextMenuContent.displayName = ContextMenuPrimitive.Content.displayName
 73: 
 74: const ContextMenuItem = React.forwardRef<
 75:   React.ElementRef<typeof ContextMenuPrimitive.Item>,
 76:   React.ComponentPropsWithoutRef<typeof ContextMenuPrimitive.Item> & {
 77:     inset?: boolean
 78:   }
 79: >(({ className, inset, ...props }, ref) => (
 80:   <ContextMenuPrimitive.Item
 81:     ref={ref}
 82:     className={cn(
 83:       "relative flex cursor-default select-none items-center rounded-sm px-2 py-1.5 text-sm outline-none focus:bg-accent focus:text-accent-foreground data-[disabled]:pointer-events-none data-[disabled]:opacity-50",
 84:       inset && "pl-8",
 85:       className
 86:     )}
 87:     {...props}
 88:   />
 89: ))
 90: ContextMenuItem.displayName = ContextMenuPrimitive.Item.displayName
 91: 
 92: const ContextMenuCheckboxItem = React.forwardRef<
 93:   React.ElementRef<typeof ContextMenuPrimitive.CheckboxItem>,
 94:   React.ComponentPropsWithoutRef<typeof ContextMenuPrimitive.CheckboxItem>
 95: >(({ className, children, checked, ...props }, ref) => (
 96:   <ContextMenuPrimitive.CheckboxItem
 97:     ref={ref}
 98:     className={cn(
 99:       "relative flex cursor-default select-none items-center rounded-sm py-1.5 pl-8 pr-2 text-sm outline-none focus:bg-accent focus:text-accent-foreground data-[disabled]:pointer-events-none data-[disabled]:opacity-50",
100:       className
101:     )}
102:     checked={checked}
103:     {...props}
104:   >
105:     <span className="absolute left-2 flex h-3.5 w-3.5 items-center justify-center">
106:       <ContextMenuPrimitive.ItemIndicator>
107:         <Check className="h-4 w-4" />
108:       </ContextMenuPrimitive.ItemIndicator>
109:     </span>
110:     {children}
111:   </ContextMenuPrimitive.CheckboxItem>
112: ))
113: ContextMenuCheckboxItem.displayName =
114:   ContextMenuPrimitive.CheckboxItem.displayName
115: 
116: const ContextMenuRadioItem = React.forwardRef<
117:   React.ElementRef<typeof ContextMenuPrimitive.RadioItem>,
118:   React.ComponentPropsWithoutRef<typeof ContextMenuPrimitive.RadioItem>
119: >(({ className, children, ...props }, ref) => (
120:   <ContextMenuPrimitive.RadioItem
121:     ref={ref}
122:     className={cn(
123:       "relative flex cursor-default select-none items-center rounded-sm py-1.5 pl-8 pr-2 text-sm outline-none focus:bg-accent focus:text-accent-foreground data-[disabled]:pointer-events-none data-[disabled]:opacity-50",
124:       className
125:     )}
126:     {...props}
127:   >
128:     <span className="absolute left-2 flex h-3.5 w-3.5 items-center justify-center">
129:       <ContextMenuPrimitive.ItemIndicator>
130:         <Circle className="h-4 w-4 fill-current" />
131:       </ContextMenuPrimitive.ItemIndicator>
132:     </span>
133:     {children}
134:   </ContextMenuPrimitive.RadioItem>
135: ))
136: ContextMenuRadioItem.displayName = ContextMenuPrimitive.RadioItem.displayName
137: 
138: const ContextMenuLabel = React.forwardRef<
139:   React.ElementRef<typeof ContextMenuPrimitive.Label>,
140:   React.ComponentPropsWithoutRef<typeof ContextMenuPrimitive.Label> & {
141:     inset?: boolean
142:   }
143: >(({ className, inset, ...props }, ref) => (
144:   <ContextMenuPrimitive.Label
145:     ref={ref}
146:     className={cn(
147:       "px-2 py-1.5 text-sm font-semibold text-foreground",
148:       inset && "pl-8",
149:       className
150:     )}
151:     {...props}
152:   />
153: ))
154: ContextMenuLabel.displayName = ContextMenuPrimitive.Label.displayName
155: 
156: const ContextMenuSeparator = React.forwardRef<
157:   React.ElementRef<typeof ContextMenuPrimitive.Separator>,
158:   React.ComponentPropsWithoutRef<typeof ContextMenuPrimitive.Separator>
159: >(({ className, ...props }, ref) => (
160:   <ContextMenuPrimitive.Separator
161:     ref={ref}
162:     className={cn("-mx-1 my-1 h-px bg-border", className)}
163:     {...props}
164:   />
165: ))
166: ContextMenuSeparator.displayName = ContextMenuPrimitive.Separator.displayName
167: 
168: const ContextMenuShortcut = ({
169:   className,
170:   ...props
171: }: React.HTMLAttributes<HTMLSpanElement>) => {
172:   return (
173:     <span
174:       className={cn(
175:         "ml-auto text-xs tracking-widest text-muted-foreground",
176:         className
177:       )}
178:       {...props}
179:     />
180:   )
181: }
182: ContextMenuShortcut.displayName = "ContextMenuShortcut"
183: 
184: export {
185:   ContextMenu,
186:   ContextMenuTrigger,
187:   ContextMenuContent,
188:   ContextMenuItem,
189:   ContextMenuCheckboxItem,
190:   ContextMenuRadioItem,
191:   ContextMenuLabel,
192:   ContextMenuSeparator,
193:   ContextMenuShortcut,
194:   ContextMenuGroup,
195:   ContextMenuPortal,
196:   ContextMenuSub,
197:   ContextMenuSubContent,
198:   ContextMenuSubTrigger,
199:   ContextMenuRadioGroup,
200: }
````

## File: components/examples/ui/dialog.tsx
````typescript
  1: import * as React from "react"
  2: import * as DialogPrimitive from "@radix-ui/react-dialog"
  3: import { X } from "lucide-react"
  4: 
  5: import { cn } from "@/lib/utils"
  6: 
  7: const Dialog = DialogPrimitive.Root
  8: 
  9: const DialogTrigger = DialogPrimitive.Trigger
 10: 
 11: const DialogPortal = DialogPrimitive.Portal
 12: 
 13: const DialogClose = DialogPrimitive.Close
 14: 
 15: const DialogOverlay = React.forwardRef<
 16:   React.ElementRef<typeof DialogPrimitive.Overlay>,
 17:   React.ComponentPropsWithoutRef<typeof DialogPrimitive.Overlay>
 18: >(({ className, ...props }, ref) => (
 19:   <DialogPrimitive.Overlay
 20:     ref={ref}
 21:     className={cn(
 22:       "fixed inset-0 z-50 bg-black/80  data-[state=open]:animate-in data-[state=closed]:animate-out data-[state=closed]:fade-out-0 data-[state=open]:fade-in-0",
 23:       className
 24:     )}
 25:     {...props}
 26:   />
 27: ))
 28: DialogOverlay.displayName = DialogPrimitive.Overlay.displayName
 29: 
 30: const DialogContent = React.forwardRef<
 31:   React.ElementRef<typeof DialogPrimitive.Content>,
 32:   React.ComponentPropsWithoutRef<typeof DialogPrimitive.Content>
 33: >(({ className, children, ...props }, ref) => (
 34:   <DialogPortal>
 35:     <DialogOverlay />
 36:     <DialogPrimitive.Content
 37:       ref={ref}
 38:       className={cn(
 39:         "fixed left-[50%] top-[50%] z-50 grid w-full max-w-lg translate-x-[-50%] translate-y-[-50%] gap-4 border bg-background p-6 shadow-lg duration-200 data-[state=open]:animate-in data-[state=closed]:animate-out data-[state=closed]:fade-out-0 data-[state=open]:fade-in-0 data-[state=closed]:zoom-out-95 data-[state=open]:zoom-in-95 data-[state=closed]:slide-out-to-left-1/2 data-[state=closed]:slide-out-to-top-[48%] data-[state=open]:slide-in-from-left-1/2 data-[state=open]:slide-in-from-top-[48%] sm:rounded-lg",
 40:         className
 41:       )}
 42:       {...props}
 43:     >
 44:       {children}
 45:       <DialogPrimitive.Close className="absolute right-4 top-4 rounded-sm opacity-70 ring-offset-background transition-opacity hover:opacity-100 focus:outline-none focus:ring-2 focus:ring-ring focus:ring-offset-2 disabled:pointer-events-none data-[state=open]:bg-accent data-[state=open]:text-muted-foreground">
 46:         <X className="h-4 w-4" />
 47:         <span className="sr-only">Close</span>
 48:       </DialogPrimitive.Close>
 49:     </DialogPrimitive.Content>
 50:   </DialogPortal>
 51: ))
 52: DialogContent.displayName = DialogPrimitive.Content.displayName
 53: 
 54: const DialogHeader = ({
 55:   className,
 56:   ...props
 57: }: React.HTMLAttributes<HTMLDivElement>) => (
 58:   <div
 59:     className={cn(
 60:       "flex flex-col space-y-1.5 text-center sm:text-left",
 61:       className
 62:     )}
 63:     {...props}
 64:   />
 65: )
 66: DialogHeader.displayName = "DialogHeader"
 67: 
 68: const DialogFooter = ({
 69:   className,
 70:   ...props
 71: }: React.HTMLAttributes<HTMLDivElement>) => (
 72:   <div
 73:     className={cn(
 74:       "flex flex-col-reverse sm:flex-row sm:justify-end sm:space-x-2",
 75:       className
 76:     )}
 77:     {...props}
 78:   />
 79: )
 80: DialogFooter.displayName = "DialogFooter"
 81: 
 82: const DialogTitle = React.forwardRef<
 83:   React.ElementRef<typeof DialogPrimitive.Title>,
 84:   React.ComponentPropsWithoutRef<typeof DialogPrimitive.Title>
 85: >(({ className, ...props }, ref) => (
 86:   <DialogPrimitive.Title
 87:     ref={ref}
 88:     className={cn(
 89:       "text-lg font-semibold leading-none tracking-tight",
 90:       className
 91:     )}
 92:     {...props}
 93:   />
 94: ))
 95: DialogTitle.displayName = DialogPrimitive.Title.displayName
 96: 
 97: const DialogDescription = React.forwardRef<
 98:   React.ElementRef<typeof DialogPrimitive.Description>,
 99:   React.ComponentPropsWithoutRef<typeof DialogPrimitive.Description>
100: >(({ className, ...props }, ref) => (
101:   <DialogPrimitive.Description
102:     ref={ref}
103:     className={cn("text-sm text-muted-foreground", className)}
104:     {...props}
105:   />
106: ))
107: DialogDescription.displayName = DialogPrimitive.Description.displayName
108: 
109: export {
110:   Dialog,
111:   DialogPortal,
112:   DialogOverlay,
113:   DialogTrigger,
114:   DialogClose,
115:   DialogContent,
116:   DialogHeader,
117:   DialogFooter,
118:   DialogTitle,
119:   DialogDescription,
120: }
````

## File: components/examples/ui/drawer.tsx
````typescript
  1: "use client"
  2: 
  3: import * as React from "react"
  4: import { Drawer as DrawerPrimitive } from "vaul"
  5: 
  6: import { cn } from "@/lib/utils"
  7: 
  8: const Drawer = ({
  9:   shouldScaleBackground = true,
 10:   ...props
 11: }: React.ComponentProps<typeof DrawerPrimitive.Root>) => (
 12:   <DrawerPrimitive.Root
 13:     shouldScaleBackground={shouldScaleBackground}
 14:     {...props}
 15:   />
 16: )
 17: Drawer.displayName = "Drawer"
 18: 
 19: const DrawerTrigger = DrawerPrimitive.Trigger
 20: 
 21: const DrawerPortal = DrawerPrimitive.Portal
 22: 
 23: const DrawerClose = DrawerPrimitive.Close
 24: 
 25: const DrawerOverlay = React.forwardRef<
 26:   React.ElementRef<typeof DrawerPrimitive.Overlay>,
 27:   React.ComponentPropsWithoutRef<typeof DrawerPrimitive.Overlay>
 28: >(({ className, ...props }, ref) => (
 29:   <DrawerPrimitive.Overlay
 30:     ref={ref}
 31:     className={cn("fixed inset-0 z-50 bg-black/80", className)}
 32:     {...props}
 33:   />
 34: ))
 35: DrawerOverlay.displayName = DrawerPrimitive.Overlay.displayName
 36: 
 37: const DrawerContent = React.forwardRef<
 38:   React.ElementRef<typeof DrawerPrimitive.Content>,
 39:   React.ComponentPropsWithoutRef<typeof DrawerPrimitive.Content>
 40: >(({ className, children, ...props }, ref) => (
 41:   <DrawerPortal>
 42:     <DrawerOverlay />
 43:     <DrawerPrimitive.Content
 44:       ref={ref}
 45:       className={cn(
 46:         "fixed inset-x-0 bottom-0 z-50 mt-24 flex h-auto flex-col rounded-t-[10px] border bg-background",
 47:         className
 48:       )}
 49:       {...props}
 50:     >
 51:       <div className="mx-auto mt-4 h-2 w-[100px] rounded-full bg-muted" />
 52:       {children}
 53:     </DrawerPrimitive.Content>
 54:   </DrawerPortal>
 55: ))
 56: DrawerContent.displayName = "DrawerContent"
 57: 
 58: const DrawerHeader = ({
 59:   className,
 60:   ...props
 61: }: React.HTMLAttributes<HTMLDivElement>) => (
 62:   <div
 63:     className={cn("grid gap-1.5 p-4 text-center sm:text-left", className)}
 64:     {...props}
 65:   />
 66: )
 67: DrawerHeader.displayName = "DrawerHeader"
 68: 
 69: const DrawerFooter = ({
 70:   className,
 71:   ...props
 72: }: React.HTMLAttributes<HTMLDivElement>) => (
 73:   <div
 74:     className={cn("mt-auto flex flex-col gap-2 p-4", className)}
 75:     {...props}
 76:   />
 77: )
 78: DrawerFooter.displayName = "DrawerFooter"
 79: 
 80: const DrawerTitle = React.forwardRef<
 81:   React.ElementRef<typeof DrawerPrimitive.Title>,
 82:   React.ComponentPropsWithoutRef<typeof DrawerPrimitive.Title>
 83: >(({ className, ...props }, ref) => (
 84:   <DrawerPrimitive.Title
 85:     ref={ref}
 86:     className={cn(
 87:       "text-lg font-semibold leading-none tracking-tight",
 88:       className
 89:     )}
 90:     {...props}
 91:   />
 92: ))
 93: DrawerTitle.displayName = DrawerPrimitive.Title.displayName
 94: 
 95: const DrawerDescription = React.forwardRef<
 96:   React.ElementRef<typeof DrawerPrimitive.Description>,
 97:   React.ComponentPropsWithoutRef<typeof DrawerPrimitive.Description>
 98: >(({ className, ...props }, ref) => (
 99:   <DrawerPrimitive.Description
100:     ref={ref}
101:     className={cn("text-sm text-muted-foreground", className)}
102:     {...props}
103:   />
104: ))
105: DrawerDescription.displayName = DrawerPrimitive.Description.displayName
106: 
107: export {
108:   Drawer,
109:   DrawerPortal,
110:   DrawerOverlay,
111:   DrawerTrigger,
112:   DrawerClose,
113:   DrawerContent,
114:   DrawerHeader,
115:   DrawerFooter,
116:   DrawerTitle,
117:   DrawerDescription,
118: }
````

## File: components/examples/ui/dropdown-menu.tsx
````typescript
  1: "use client"
  2: 
  3: import * as React from "react"
  4: import * as DropdownMenuPrimitive from "@radix-ui/react-dropdown-menu"
  5: import { Check, ChevronRight, Circle } from "lucide-react"
  6: 
  7: import { cn } from "@/lib/utils"
  8: 
  9: const DropdownMenu = DropdownMenuPrimitive.Root
 10: 
 11: const DropdownMenuTrigger = DropdownMenuPrimitive.Trigger
 12: 
 13: const DropdownMenuGroup = DropdownMenuPrimitive.Group
 14: 
 15: const DropdownMenuPortal = DropdownMenuPrimitive.Portal
 16: 
 17: const DropdownMenuSub = DropdownMenuPrimitive.Sub
 18: 
 19: const DropdownMenuRadioGroup = DropdownMenuPrimitive.RadioGroup
 20: 
 21: const DropdownMenuSubTrigger = React.forwardRef<
 22:   React.ElementRef<typeof DropdownMenuPrimitive.SubTrigger>,
 23:   React.ComponentPropsWithoutRef<typeof DropdownMenuPrimitive.SubTrigger> & {
 24:     inset?: boolean
 25:   }
 26: >(({ className, inset, children, ...props }, ref) => (
 27:   <DropdownMenuPrimitive.SubTrigger
 28:     ref={ref}
 29:     className={cn(
 30:       "flex cursor-default select-none items-center gap-2 rounded-sm px-2 py-1.5 text-sm outline-none focus:bg-accent data-[state=open]:bg-accent [&_svg]:pointer-events-none [&_svg]:size-4 [&_svg]:shrink-0",
 31:       inset && "pl-8",
 32:       className
 33:     )}
 34:     {...props}
 35:   >
 36:     {children}
 37:     <ChevronRight className="ml-auto" />
 38:   </DropdownMenuPrimitive.SubTrigger>
 39: ))
 40: DropdownMenuSubTrigger.displayName =
 41:   DropdownMenuPrimitive.SubTrigger.displayName
 42: 
 43: const DropdownMenuSubContent = React.forwardRef<
 44:   React.ElementRef<typeof DropdownMenuPrimitive.SubContent>,
 45:   React.ComponentPropsWithoutRef<typeof DropdownMenuPrimitive.SubContent>
 46: >(({ className, ...props }, ref) => (
 47:   <DropdownMenuPrimitive.SubContent
 48:     ref={ref}
 49:     className={cn(
 50:       "z-50 min-w-[8rem] overflow-hidden rounded-md border bg-popover p-1 text-popover-foreground shadow-lg data-[state=open]:animate-in data-[state=closed]:animate-out data-[state=closed]:fade-out-0 data-[state=open]:fade-in-0 data-[state=closed]:zoom-out-95 data-[state=open]:zoom-in-95 data-[side=bottom]:slide-in-from-top-2 data-[side=left]:slide-in-from-right-2 data-[side=right]:slide-in-from-left-2 data-[side=top]:slide-in-from-bottom-2 origin-[--radix-dropdown-menu-content-transform-origin]",
 51:       className
 52:     )}
 53:     {...props}
 54:   />
 55: ))
 56: DropdownMenuSubContent.displayName =
 57:   DropdownMenuPrimitive.SubContent.displayName
 58: 
 59: const DropdownMenuContent = React.forwardRef<
 60:   React.ElementRef<typeof DropdownMenuPrimitive.Content>,
 61:   React.ComponentPropsWithoutRef<typeof DropdownMenuPrimitive.Content>
 62: >(({ className, sideOffset = 4, ...props }, ref) => (
 63:   <DropdownMenuPrimitive.Portal>
 64:     <DropdownMenuPrimitive.Content
 65:       ref={ref}
 66:       sideOffset={sideOffset}
 67:       className={cn(
 68:         "z-50 max-h-[var(--radix-dropdown-menu-content-available-height)] min-w-[8rem] overflow-y-auto overflow-x-hidden rounded-md border bg-popover p-1 text-popover-foreground shadow-md",
 69:         "data-[state=open]:animate-in data-[state=closed]:animate-out data-[state=closed]:fade-out-0 data-[state=open]:fade-in-0 data-[state=closed]:zoom-out-95 data-[state=open]:zoom-in-95 data-[side=bottom]:slide-in-from-top-2 data-[side=left]:slide-in-from-right-2 data-[side=right]:slide-in-from-left-2 data-[side=top]:slide-in-from-bottom-2 origin-[--radix-dropdown-menu-content-transform-origin]",
 70:         className
 71:       )}
 72:       {...props}
 73:     />
 74:   </DropdownMenuPrimitive.Portal>
 75: ))
 76: DropdownMenuContent.displayName = DropdownMenuPrimitive.Content.displayName
 77: 
 78: const DropdownMenuItem = React.forwardRef<
 79:   React.ElementRef<typeof DropdownMenuPrimitive.Item>,
 80:   React.ComponentPropsWithoutRef<typeof DropdownMenuPrimitive.Item> & {
 81:     inset?: boolean
 82:   }
 83: >(({ className, inset, ...props }, ref) => (
 84:   <DropdownMenuPrimitive.Item
 85:     ref={ref}
 86:     className={cn(
 87:       "relative flex cursor-default select-none items-center gap-2 rounded-sm px-2 py-1.5 text-sm outline-none transition-colors focus:bg-accent focus:text-accent-foreground data-[disabled]:pointer-events-none data-[disabled]:opacity-50 [&>svg]:size-4 [&>svg]:shrink-0",
 88:       inset && "pl-8",
 89:       className
 90:     )}
 91:     {...props}
 92:   />
 93: ))
 94: DropdownMenuItem.displayName = DropdownMenuPrimitive.Item.displayName
 95: 
 96: const DropdownMenuCheckboxItem = React.forwardRef<
 97:   React.ElementRef<typeof DropdownMenuPrimitive.CheckboxItem>,
 98:   React.ComponentPropsWithoutRef<typeof DropdownMenuPrimitive.CheckboxItem>
 99: >(({ className, children, checked, ...props }, ref) => (
100:   <DropdownMenuPrimitive.CheckboxItem
101:     ref={ref}
102:     className={cn(
103:       "relative flex cursor-default select-none items-center rounded-sm py-1.5 pl-8 pr-2 text-sm outline-none transition-colors focus:bg-accent focus:text-accent-foreground data-[disabled]:pointer-events-none data-[disabled]:opacity-50",
104:       className
105:     )}
106:     checked={checked}
107:     {...props}
108:   >
109:     <span className="absolute left-2 flex h-3.5 w-3.5 items-center justify-center">
110:       <DropdownMenuPrimitive.ItemIndicator>
111:         <Check className="h-4 w-4" />
112:       </DropdownMenuPrimitive.ItemIndicator>
113:     </span>
114:     {children}
115:   </DropdownMenuPrimitive.CheckboxItem>
116: ))
117: DropdownMenuCheckboxItem.displayName =
118:   DropdownMenuPrimitive.CheckboxItem.displayName
119: 
120: const DropdownMenuRadioItem = React.forwardRef<
121:   React.ElementRef<typeof DropdownMenuPrimitive.RadioItem>,
122:   React.ComponentPropsWithoutRef<typeof DropdownMenuPrimitive.RadioItem>
123: >(({ className, children, ...props }, ref) => (
124:   <DropdownMenuPrimitive.RadioItem
125:     ref={ref}
126:     className={cn(
127:       "relative flex cursor-default select-none items-center rounded-sm py-1.5 pl-8 pr-2 text-sm outline-none transition-colors focus:bg-accent focus:text-accent-foreground data-[disabled]:pointer-events-none data-[disabled]:opacity-50",
128:       className
129:     )}
130:     {...props}
131:   >
132:     <span className="absolute left-2 flex h-3.5 w-3.5 items-center justify-center">
133:       <DropdownMenuPrimitive.ItemIndicator>
134:         <Circle className="h-2 w-2 fill-current" />
135:       </DropdownMenuPrimitive.ItemIndicator>
136:     </span>
137:     {children}
138:   </DropdownMenuPrimitive.RadioItem>
139: ))
140: DropdownMenuRadioItem.displayName = DropdownMenuPrimitive.RadioItem.displayName
141: 
142: const DropdownMenuLabel = React.forwardRef<
143:   React.ElementRef<typeof DropdownMenuPrimitive.Label>,
144:   React.ComponentPropsWithoutRef<typeof DropdownMenuPrimitive.Label> & {
145:     inset?: boolean
146:   }
147: >(({ className, inset, ...props }, ref) => (
148:   <DropdownMenuPrimitive.Label
149:     ref={ref}
150:     className={cn(
151:       "px-2 py-1.5 text-sm font-semibold",
152:       inset && "pl-8",
153:       className
154:     )}
155:     {...props}
156:   />
157: ))
158: DropdownMenuLabel.displayName = DropdownMenuPrimitive.Label.displayName
159: 
160: const DropdownMenuSeparator = React.forwardRef<
161:   React.ElementRef<typeof DropdownMenuPrimitive.Separator>,
162:   React.ComponentPropsWithoutRef<typeof DropdownMenuPrimitive.Separator>
163: >(({ className, ...props }, ref) => (
164:   <DropdownMenuPrimitive.Separator
165:     ref={ref}
166:     className={cn("-mx-1 my-1 h-px bg-muted", className)}
167:     {...props}
168:   />
169: ))
170: DropdownMenuSeparator.displayName = DropdownMenuPrimitive.Separator.displayName
171: 
172: const DropdownMenuShortcut = ({
173:   className,
174:   ...props
175: }: React.HTMLAttributes<HTMLSpanElement>) => {
176:   return (
177:     <span
178:       className={cn("ml-auto text-xs tracking-widest opacity-60", className)}
179:       {...props}
180:     />
181:   )
182: }
183: DropdownMenuShortcut.displayName = "DropdownMenuShortcut"
184: 
185: export {
186:   DropdownMenu,
187:   DropdownMenuTrigger,
188:   DropdownMenuContent,
189:   DropdownMenuItem,
190:   DropdownMenuCheckboxItem,
191:   DropdownMenuRadioItem,
192:   DropdownMenuLabel,
193:   DropdownMenuSeparator,
194:   DropdownMenuShortcut,
195:   DropdownMenuGroup,
196:   DropdownMenuPortal,
197:   DropdownMenuSub,
198:   DropdownMenuSubContent,
199:   DropdownMenuSubTrigger,
200:   DropdownMenuRadioGroup,
201: }
````

## File: components/examples/ui/form.tsx
````typescript
  1: import * as React from "react"
  2: import * as LabelPrimitive from "@radix-ui/react-label"
  3: import { Slot } from "@radix-ui/react-slot"
  4: import {
  5:   Controller,
  6:   FormProvider,
  7:   useFormContext,
  8:   type ControllerProps,
  9:   type FieldPath,
 10:   type FieldValues,
 11: } from "react-hook-form"
 12: 
 13: import { cn } from "@/lib/utils"
 14: import { Label } from "@/components/ui/label"
 15: 
 16: const Form = FormProvider
 17: 
 18: type FormFieldContextValue<
 19:   TFieldValues extends FieldValues = FieldValues,
 20:   TName extends FieldPath<TFieldValues> = FieldPath<TFieldValues>
 21: > = {
 22:   name: TName
 23: }
 24: 
 25: const FormFieldContext = React.createContext<FormFieldContextValue>(
 26:   {} as FormFieldContextValue
 27: )
 28: 
 29: const FormField = <
 30:   TFieldValues extends FieldValues = FieldValues,
 31:   TName extends FieldPath<TFieldValues> = FieldPath<TFieldValues>
 32: >({
 33:   ...props
 34: }: ControllerProps<TFieldValues, TName>) => {
 35:   return (
 36:     <FormFieldContext.Provider value={{ name: props.name }}>
 37:       <Controller {...props} />
 38:     </FormFieldContext.Provider>
 39:   )
 40: }
 41: 
 42: const useFormField = () => {
 43:   const fieldContext = React.useContext(FormFieldContext)
 44:   const itemContext = React.useContext(FormItemContext)
 45:   const { getFieldState, formState } = useFormContext()
 46: 
 47:   const fieldState = getFieldState(fieldContext.name, formState)
 48: 
 49:   if (!fieldContext) {
 50:     throw new Error("useFormField should be used within <FormField>")
 51:   }
 52: 
 53:   const { id } = itemContext
 54: 
 55:   return {
 56:     id,
 57:     name: fieldContext.name,
 58:     formItemId: `${id}-form-item`,
 59:     formDescriptionId: `${id}-form-item-description`,
 60:     formMessageId: `${id}-form-item-message`,
 61:     ...fieldState,
 62:   }
 63: }
 64: 
 65: type FormItemContextValue = {
 66:   id: string
 67: }
 68: 
 69: const FormItemContext = React.createContext<FormItemContextValue>(
 70:   {} as FormItemContextValue
 71: )
 72: 
 73: const FormItem = React.forwardRef<
 74:   HTMLDivElement,
 75:   React.HTMLAttributes<HTMLDivElement>
 76: >(({ className, ...props }, ref) => {
 77:   const id = React.useId()
 78: 
 79:   return (
 80:     <FormItemContext.Provider value={{ id }}>
 81:       <div ref={ref} className={cn("space-y-2", className)} {...props} />
 82:     </FormItemContext.Provider>
 83:   )
 84: })
 85: FormItem.displayName = "FormItem"
 86: 
 87: const FormLabel = React.forwardRef<
 88:   React.ElementRef<typeof LabelPrimitive.Root>,
 89:   React.ComponentPropsWithoutRef<typeof LabelPrimitive.Root>
 90: >(({ className, ...props }, ref) => {
 91:   const { error, formItemId } = useFormField()
 92: 
 93:   return (
 94:     <Label
 95:       ref={ref}
 96:       className={cn(error && "text-destructive", className)}
 97:       htmlFor={formItemId}
 98:       {...props}
 99:     />
100:   )
101: })
102: FormLabel.displayName = "FormLabel"
103: 
104: const FormControl = React.forwardRef<
105:   React.ElementRef<typeof Slot>,
106:   React.ComponentPropsWithoutRef<typeof Slot>
107: >(({ ...props }, ref) => {
108:   const { error, formItemId, formDescriptionId, formMessageId } = useFormField()
109: 
110:   return (
111:     <Slot
112:       ref={ref}
113:       id={formItemId}
114:       aria-describedby={
115:         !error
116:           ? `${formDescriptionId}`
117:           : `${formDescriptionId} ${formMessageId}`
118:       }
119:       aria-invalid={!!error}
120:       {...props}
121:     />
122:   )
123: })
124: FormControl.displayName = "FormControl"
125: 
126: const FormDescription = React.forwardRef<
127:   HTMLParagraphElement,
128:   React.HTMLAttributes<HTMLParagraphElement>
129: >(({ className, ...props }, ref) => {
130:   const { formDescriptionId } = useFormField()
131: 
132:   return (
133:     <p
134:       ref={ref}
135:       id={formDescriptionId}
136:       className={cn("text-[0.8rem] text-muted-foreground", className)}
137:       {...props}
138:     />
139:   )
140: })
141: FormDescription.displayName = "FormDescription"
142: 
143: const FormMessage = React.forwardRef<
144:   HTMLParagraphElement,
145:   React.HTMLAttributes<HTMLParagraphElement>
146: >(({ className, children, ...props }, ref) => {
147:   const { error, formMessageId } = useFormField()
148:   const body = error ? String(error?.message ?? "") : children
149: 
150:   if (!body) {
151:     return null
152:   }
153: 
154:   return (
155:     <p
156:       ref={ref}
157:       id={formMessageId}
158:       className={cn("text-[0.8rem] font-medium text-destructive", className)}
159:       {...props}
160:     >
161:       {body}
162:     </p>
163:   )
164: })
165: FormMessage.displayName = "FormMessage"
166: 
167: export {
168:   useFormField,
169:   Form,
170:   FormItem,
171:   FormLabel,
172:   FormControl,
173:   FormDescription,
174:   FormMessage,
175:   FormField,
176: }
````

## File: components/examples/ui/hover-card.tsx
````typescript
 1: "use client"
 2: 
 3: import * as React from "react"
 4: import * as HoverCardPrimitive from "@radix-ui/react-hover-card"
 5: 
 6: import { cn } from "@/lib/utils"
 7: 
 8: const HoverCard = HoverCardPrimitive.Root
 9: 
10: const HoverCardTrigger = HoverCardPrimitive.Trigger
11: 
12: const HoverCardContent = React.forwardRef<
13:   React.ElementRef<typeof HoverCardPrimitive.Content>,
14:   React.ComponentPropsWithoutRef<typeof HoverCardPrimitive.Content>
15: >(({ className, align = "center", sideOffset = 4, ...props }, ref) => (
16:   <HoverCardPrimitive.Content
17:     ref={ref}
18:     align={align}
19:     sideOffset={sideOffset}
20:     className={cn(
21:       "z-50 w-64 rounded-md border bg-popover p-4 text-popover-foreground shadow-md outline-none data-[state=open]:animate-in data-[state=closed]:animate-out data-[state=closed]:fade-out-0 data-[state=open]:fade-in-0 data-[state=closed]:zoom-out-95 data-[state=open]:zoom-in-95 data-[side=bottom]:slide-in-from-top-2 data-[side=left]:slide-in-from-right-2 data-[side=right]:slide-in-from-left-2 data-[side=top]:slide-in-from-bottom-2 origin-[--radix-hover-card-content-transform-origin]",
22:       className
23:     )}
24:     {...props}
25:   />
26: ))
27: HoverCardContent.displayName = HoverCardPrimitive.Content.displayName
28: 
29: export { HoverCard, HoverCardTrigger, HoverCardContent }
````

## File: components/examples/ui/input.tsx
````typescript
 1: import * as React from "react"
 2: 
 3: import { cn } from "@/lib/utils"
 4: 
 5: const Input = React.forwardRef<HTMLInputElement, React.ComponentProps<"input">>(
 6:   ({ className, type, ...props }, ref) => {
 7:     return (
 8:       <input
 9:         type={type}
10:         className={cn(
11:           "flex h-9 w-full rounded-md border border-input bg-transparent px-3 py-1 text-base shadow-sm transition-colors file:border-0 file:bg-transparent file:text-sm file:font-medium file:text-foreground placeholder:text-muted-foreground focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-ring disabled:cursor-not-allowed disabled:opacity-50 md:text-sm",
12:           className
13:         )}
14:         ref={ref}
15:         {...props}
16:       />
17:     )
18:   }
19: )
20: Input.displayName = "Input"
21: 
22: export { Input }
````

## File: components/examples/ui/label.tsx
````typescript
 1: "use client"
 2: 
 3: import * as React from "react"
 4: import * as LabelPrimitive from "@radix-ui/react-label"
 5: import { cva, type VariantProps } from "class-variance-authority"
 6: 
 7: import { cn } from "@/lib/utils"
 8: 
 9: const labelVariants = cva(
10:   "text-sm font-medium leading-none peer-disabled:cursor-not-allowed peer-disabled:opacity-70"
11: )
12: 
13: const Label = React.forwardRef<
14:   React.ElementRef<typeof LabelPrimitive.Root>,
15:   React.ComponentPropsWithoutRef<typeof LabelPrimitive.Root> &
16:     VariantProps<typeof labelVariants>
17: >(({ className, ...props }, ref) => (
18:   <LabelPrimitive.Root
19:     ref={ref}
20:     className={cn(labelVariants(), className)}
21:     {...props}
22:   />
23: ))
24: Label.displayName = LabelPrimitive.Root.displayName
25: 
26: export { Label }
````

## File: components/examples/ui/menubar.tsx
````typescript
  1: "use client"
  2: 
  3: import * as React from "react"
  4: import * as MenubarPrimitive from "@radix-ui/react-menubar"
  5: import { Check, ChevronRight, Circle } from "lucide-react"
  6: 
  7: import { cn } from "@/lib/utils"
  8: 
  9: function MenubarMenu({
 10:   ...props
 11: }: React.ComponentProps<typeof MenubarPrimitive.Menu>) {
 12:   return <MenubarPrimitive.Menu {...props} />
 13: }
 14: 
 15: function MenubarGroup({
 16:   ...props
 17: }: React.ComponentProps<typeof MenubarPrimitive.Group>) {
 18:   return <MenubarPrimitive.Group {...props} />
 19: }
 20: 
 21: function MenubarPortal({
 22:   ...props
 23: }: React.ComponentProps<typeof MenubarPrimitive.Portal>) {
 24:   return <MenubarPrimitive.Portal {...props} />
 25: }
 26: 
 27: function MenubarRadioGroup({
 28:   ...props
 29: }: React.ComponentProps<typeof MenubarPrimitive.RadioGroup>) {
 30:   return <MenubarPrimitive.RadioGroup {...props} />
 31: }
 32: 
 33: function MenubarSub({
 34:   ...props
 35: }: React.ComponentProps<typeof MenubarPrimitive.Sub>) {
 36:   return <MenubarPrimitive.Sub data-slot="menubar-sub" {...props} />
 37: }
 38: 
 39: const Menubar = React.forwardRef<
 40:   React.ElementRef<typeof MenubarPrimitive.Root>,
 41:   React.ComponentPropsWithoutRef<typeof MenubarPrimitive.Root>
 42: >(({ className, ...props }, ref) => (
 43:   <MenubarPrimitive.Root
 44:     ref={ref}
 45:     className={cn(
 46:       "flex h-9 items-center space-x-1 rounded-md border bg-background p-1 shadow-sm",
 47:       className
 48:     )}
 49:     {...props}
 50:   />
 51: ))
 52: Menubar.displayName = MenubarPrimitive.Root.displayName
 53: 
 54: const MenubarTrigger = React.forwardRef<
 55:   React.ElementRef<typeof MenubarPrimitive.Trigger>,
 56:   React.ComponentPropsWithoutRef<typeof MenubarPrimitive.Trigger>
 57: >(({ className, ...props }, ref) => (
 58:   <MenubarPrimitive.Trigger
 59:     ref={ref}
 60:     className={cn(
 61:       "flex cursor-default select-none items-center rounded-sm px-3 py-1 text-sm font-medium outline-none focus:bg-accent focus:text-accent-foreground data-[state=open]:bg-accent data-[state=open]:text-accent-foreground",
 62:       className
 63:     )}
 64:     {...props}
 65:   />
 66: ))
 67: MenubarTrigger.displayName = MenubarPrimitive.Trigger.displayName
 68: 
 69: const MenubarSubTrigger = React.forwardRef<
 70:   React.ElementRef<typeof MenubarPrimitive.SubTrigger>,
 71:   React.ComponentPropsWithoutRef<typeof MenubarPrimitive.SubTrigger> & {
 72:     inset?: boolean
 73:   }
 74: >(({ className, inset, children, ...props }, ref) => (
 75:   <MenubarPrimitive.SubTrigger
 76:     ref={ref}
 77:     className={cn(
 78:       "flex cursor-default select-none items-center rounded-sm px-2 py-1.5 text-sm outline-none focus:bg-accent focus:text-accent-foreground data-[state=open]:bg-accent data-[state=open]:text-accent-foreground",
 79:       inset && "pl-8",
 80:       className
 81:     )}
 82:     {...props}
 83:   >
 84:     {children}
 85:     <ChevronRight className="ml-auto h-4 w-4" />
 86:   </MenubarPrimitive.SubTrigger>
 87: ))
 88: MenubarSubTrigger.displayName = MenubarPrimitive.SubTrigger.displayName
 89: 
 90: const MenubarSubContent = React.forwardRef<
 91:   React.ElementRef<typeof MenubarPrimitive.SubContent>,
 92:   React.ComponentPropsWithoutRef<typeof MenubarPrimitive.SubContent>
 93: >(({ className, ...props }, ref) => (
 94:   <MenubarPrimitive.SubContent
 95:     ref={ref}
 96:     className={cn(
 97:       "z-50 min-w-[8rem] overflow-hidden rounded-md border bg-popover p-1 text-popover-foreground shadow-lg data-[state=open]:animate-in data-[state=closed]:animate-out data-[state=closed]:fade-out-0 data-[state=open]:fade-in-0 data-[state=closed]:zoom-out-95 data-[state=open]:zoom-in-95 data-[side=bottom]:slide-in-from-top-2 data-[side=left]:slide-in-from-right-2 data-[side=right]:slide-in-from-left-2 data-[side=top]:slide-in-from-bottom-2 origin-[--radix-menubar-content-transform-origin]",
 98:       className
 99:     )}
100:     {...props}
101:   />
102: ))
103: MenubarSubContent.displayName = MenubarPrimitive.SubContent.displayName
104: 
105: const MenubarContent = React.forwardRef<
106:   React.ElementRef<typeof MenubarPrimitive.Content>,
107:   React.ComponentPropsWithoutRef<typeof MenubarPrimitive.Content>
108: >(
109:   (
110:     { className, align = "start", alignOffset = -4, sideOffset = 8, ...props },
111:     ref
112:   ) => (
113:     <MenubarPrimitive.Portal>
114:       <MenubarPrimitive.Content
115:         ref={ref}
116:         align={align}
117:         alignOffset={alignOffset}
118:         sideOffset={sideOffset}
119:         className={cn(
120:           "z-50 min-w-[12rem] overflow-hidden rounded-md border bg-popover p-1 text-popover-foreground shadow-md data-[state=open]:animate-in data-[state=closed]:fade-out-0 data-[state=open]:fade-in-0 data-[state=closed]:zoom-out-95 data-[state=open]:zoom-in-95 data-[side=bottom]:slide-in-from-top-2 data-[side=left]:slide-in-from-right-2 data-[side=right]:slide-in-from-left-2 data-[side=top]:slide-in-from-bottom-2 origin-[--radix-menubar-content-transform-origin]",
121:           className
122:         )}
123:         {...props}
124:       />
125:     </MenubarPrimitive.Portal>
126:   )
127: )
128: MenubarContent.displayName = MenubarPrimitive.Content.displayName
129: 
130: const MenubarItem = React.forwardRef<
131:   React.ElementRef<typeof MenubarPrimitive.Item>,
132:   React.ComponentPropsWithoutRef<typeof MenubarPrimitive.Item> & {
133:     inset?: boolean
134:   }
135: >(({ className, inset, ...props }, ref) => (
136:   <MenubarPrimitive.Item
137:     ref={ref}
138:     className={cn(
139:       "relative flex cursor-default select-none items-center rounded-sm px-2 py-1.5 text-sm outline-none focus:bg-accent focus:text-accent-foreground data-[disabled]:pointer-events-none data-[disabled]:opacity-50",
140:       inset && "pl-8",
141:       className
142:     )}
143:     {...props}
144:   />
145: ))
146: MenubarItem.displayName = MenubarPrimitive.Item.displayName
147: 
148: const MenubarCheckboxItem = React.forwardRef<
149:   React.ElementRef<typeof MenubarPrimitive.CheckboxItem>,
150:   React.ComponentPropsWithoutRef<typeof MenubarPrimitive.CheckboxItem>
151: >(({ className, children, checked, ...props }, ref) => (
152:   <MenubarPrimitive.CheckboxItem
153:     ref={ref}
154:     className={cn(
155:       "relative flex cursor-default select-none items-center rounded-sm py-1.5 pl-8 pr-2 text-sm outline-none focus:bg-accent focus:text-accent-foreground data-[disabled]:pointer-events-none data-[disabled]:opacity-50",
156:       className
157:     )}
158:     checked={checked}
159:     {...props}
160:   >
161:     <span className="absolute left-2 flex h-3.5 w-3.5 items-center justify-center">
162:       <MenubarPrimitive.ItemIndicator>
163:         <Check className="h-4 w-4" />
164:       </MenubarPrimitive.ItemIndicator>
165:     </span>
166:     {children}
167:   </MenubarPrimitive.CheckboxItem>
168: ))
169: MenubarCheckboxItem.displayName = MenubarPrimitive.CheckboxItem.displayName
170: 
171: const MenubarRadioItem = React.forwardRef<
172:   React.ElementRef<typeof MenubarPrimitive.RadioItem>,
173:   React.ComponentPropsWithoutRef<typeof MenubarPrimitive.RadioItem>
174: >(({ className, children, ...props }, ref) => (
175:   <MenubarPrimitive.RadioItem
176:     ref={ref}
177:     className={cn(
178:       "relative flex cursor-default select-none items-center rounded-sm py-1.5 pl-8 pr-2 text-sm outline-none focus:bg-accent focus:text-accent-foreground data-[disabled]:pointer-events-none data-[disabled]:opacity-50",
179:       className
180:     )}
181:     {...props}
182:   >
183:     <span className="absolute left-2 flex h-3.5 w-3.5 items-center justify-center">
184:       <MenubarPrimitive.ItemIndicator>
185:         <Circle className="h-4 w-4 fill-current" />
186:       </MenubarPrimitive.ItemIndicator>
187:     </span>
188:     {children}
189:   </MenubarPrimitive.RadioItem>
190: ))
191: MenubarRadioItem.displayName = MenubarPrimitive.RadioItem.displayName
192: 
193: const MenubarLabel = React.forwardRef<
194:   React.ElementRef<typeof MenubarPrimitive.Label>,
195:   React.ComponentPropsWithoutRef<typeof MenubarPrimitive.Label> & {
196:     inset?: boolean
197:   }
198: >(({ className, inset, ...props }, ref) => (
199:   <MenubarPrimitive.Label
200:     ref={ref}
201:     className={cn(
202:       "px-2 py-1.5 text-sm font-semibold",
203:       inset && "pl-8",
204:       className
205:     )}
206:     {...props}
207:   />
208: ))
209: MenubarLabel.displayName = MenubarPrimitive.Label.displayName
210: 
211: const MenubarSeparator = React.forwardRef<
212:   React.ElementRef<typeof MenubarPrimitive.Separator>,
213:   React.ComponentPropsWithoutRef<typeof MenubarPrimitive.Separator>
214: >(({ className, ...props }, ref) => (
215:   <MenubarPrimitive.Separator
216:     ref={ref}
217:     className={cn("-mx-1 my-1 h-px bg-muted", className)}
218:     {...props}
219:   />
220: ))
221: MenubarSeparator.displayName = MenubarPrimitive.Separator.displayName
222: 
223: const MenubarShortcut = ({
224:   className,
225:   ...props
226: }: React.HTMLAttributes<HTMLSpanElement>) => {
227:   return (
228:     <span
229:       className={cn(
230:         "ml-auto text-xs tracking-widest text-muted-foreground",
231:         className
232:       )}
233:       {...props}
234:     />
235:   )
236: }
237: MenubarShortcut.displayname = "MenubarShortcut"
238: 
239: export {
240:   Menubar,
241:   MenubarMenu,
242:   MenubarTrigger,
243:   MenubarContent,
244:   MenubarItem,
245:   MenubarSeparator,
246:   MenubarLabel,
247:   MenubarCheckboxItem,
248:   MenubarRadioGroup,
249:   MenubarRadioItem,
250:   MenubarPortal,
251:   MenubarSubContent,
252:   MenubarSubTrigger,
253:   MenubarGroup,
254:   MenubarSub,
255:   MenubarShortcut,
256: }
````

## File: components/examples/ui/navigation-menu.tsx
````typescript
  1: import * as React from "react"
  2: import * as NavigationMenuPrimitive from "@radix-ui/react-navigation-menu"
  3: import { cva } from "class-variance-authority"
  4: import { ChevronDown } from "lucide-react"
  5: 
  6: import { cn } from "@/lib/utils"
  7: 
  8: const NavigationMenu = React.forwardRef<
  9:   React.ElementRef<typeof NavigationMenuPrimitive.Root>,
 10:   React.ComponentPropsWithoutRef<typeof NavigationMenuPrimitive.Root>
 11: >(({ className, children, ...props }, ref) => (
 12:   <NavigationMenuPrimitive.Root
 13:     ref={ref}
 14:     className={cn(
 15:       "relative z-10 flex max-w-max flex-1 items-center justify-center",
 16:       className
 17:     )}
 18:     {...props}
 19:   >
 20:     {children}
 21:     <NavigationMenuViewport />
 22:   </NavigationMenuPrimitive.Root>
 23: ))
 24: NavigationMenu.displayName = NavigationMenuPrimitive.Root.displayName
 25: 
 26: const NavigationMenuList = React.forwardRef<
 27:   React.ElementRef<typeof NavigationMenuPrimitive.List>,
 28:   React.ComponentPropsWithoutRef<typeof NavigationMenuPrimitive.List>
 29: >(({ className, ...props }, ref) => (
 30:   <NavigationMenuPrimitive.List
 31:     ref={ref}
 32:     className={cn(
 33:       "group flex flex-1 list-none items-center justify-center space-x-1",
 34:       className
 35:     )}
 36:     {...props}
 37:   />
 38: ))
 39: NavigationMenuList.displayName = NavigationMenuPrimitive.List.displayName
 40: 
 41: const NavigationMenuItem = NavigationMenuPrimitive.Item
 42: 
 43: const navigationMenuTriggerStyle = cva(
 44:   "group inline-flex h-9 w-max items-center justify-center rounded-md bg-background px-4 py-2 text-sm font-medium transition-colors hover:bg-accent hover:text-accent-foreground focus:bg-accent focus:text-accent-foreground focus:outline-none disabled:pointer-events-none disabled:opacity-50 data-[state=open]:text-accent-foreground data-[state=open]:bg-accent/50 data-[state=open]:hover:bg-accent data-[state=open]:focus:bg-accent"
 45: )
 46: 
 47: const NavigationMenuTrigger = React.forwardRef<
 48:   React.ElementRef<typeof NavigationMenuPrimitive.Trigger>,
 49:   React.ComponentPropsWithoutRef<typeof NavigationMenuPrimitive.Trigger>
 50: >(({ className, children, ...props }, ref) => (
 51:   <NavigationMenuPrimitive.Trigger
 52:     ref={ref}
 53:     className={cn(navigationMenuTriggerStyle(), "group", className)}
 54:     {...props}
 55:   >
 56:     {children}{" "}
 57:     <ChevronDown
 58:       className="relative top-[1px] ml-1 h-3 w-3 transition duration-300 group-data-[state=open]:rotate-180"
 59:       aria-hidden="true"
 60:     />
 61:   </NavigationMenuPrimitive.Trigger>
 62: ))
 63: NavigationMenuTrigger.displayName = NavigationMenuPrimitive.Trigger.displayName
 64: 
 65: const NavigationMenuContent = React.forwardRef<
 66:   React.ElementRef<typeof NavigationMenuPrimitive.Content>,
 67:   React.ComponentPropsWithoutRef<typeof NavigationMenuPrimitive.Content>
 68: >(({ className, ...props }, ref) => (
 69:   <NavigationMenuPrimitive.Content
 70:     ref={ref}
 71:     className={cn(
 72:       "left-0 top-0 w-full data-[motion^=from-]:animate-in data-[motion^=to-]:animate-out data-[motion^=from-]:fade-in data-[motion^=to-]:fade-out data-[motion=from-end]:slide-in-from-right-52 data-[motion=from-start]:slide-in-from-left-52 data-[motion=to-end]:slide-out-to-right-52 data-[motion=to-start]:slide-out-to-left-52 md:absolute md:w-auto ",
 73:       className
 74:     )}
 75:     {...props}
 76:   />
 77: ))
 78: NavigationMenuContent.displayName = NavigationMenuPrimitive.Content.displayName
 79: 
 80: const NavigationMenuLink = NavigationMenuPrimitive.Link
 81: 
 82: const NavigationMenuViewport = React.forwardRef<
 83:   React.ElementRef<typeof NavigationMenuPrimitive.Viewport>,
 84:   React.ComponentPropsWithoutRef<typeof NavigationMenuPrimitive.Viewport>
 85: >(({ className, ...props }, ref) => (
 86:   <div className={cn("absolute left-0 top-full flex justify-center")}>
 87:     <NavigationMenuPrimitive.Viewport
 88:       className={cn(
 89:         "origin-top-center relative mt-1.5 h-[var(--radix-navigation-menu-viewport-height)] w-full overflow-hidden rounded-md border bg-popover text-popover-foreground shadow data-[state=open]:animate-in data-[state=closed]:animate-out data-[state=closed]:zoom-out-95 data-[state=open]:zoom-in-90 md:w-[var(--radix-navigation-menu-viewport-width)]",
 90:         className
 91:       )}
 92:       ref={ref}
 93:       {...props}
 94:     />
 95:   </div>
 96: ))
 97: NavigationMenuViewport.displayName =
 98:   NavigationMenuPrimitive.Viewport.displayName
 99: 
100: const NavigationMenuIndicator = React.forwardRef<
101:   React.ElementRef<typeof NavigationMenuPrimitive.Indicator>,
102:   React.ComponentPropsWithoutRef<typeof NavigationMenuPrimitive.Indicator>
103: >(({ className, ...props }, ref) => (
104:   <NavigationMenuPrimitive.Indicator
105:     ref={ref}
106:     className={cn(
107:       "top-full z-[1] flex h-1.5 items-end justify-center overflow-hidden data-[state=visible]:animate-in data-[state=hidden]:animate-out data-[state=hidden]:fade-out data-[state=visible]:fade-in",
108:       className
109:     )}
110:     {...props}
111:   >
112:     <div className="relative top-[60%] h-2 w-2 rotate-45 rounded-tl-sm bg-border shadow-md" />
113:   </NavigationMenuPrimitive.Indicator>
114: ))
115: NavigationMenuIndicator.displayName =
116:   NavigationMenuPrimitive.Indicator.displayName
117: 
118: export {
119:   navigationMenuTriggerStyle,
120:   NavigationMenu,
121:   NavigationMenuList,
122:   NavigationMenuItem,
123:   NavigationMenuContent,
124:   NavigationMenuTrigger,
125:   NavigationMenuLink,
126:   NavigationMenuIndicator,
127:   NavigationMenuViewport,
128: }
````

## File: components/examples/ui/popover.tsx
````typescript
 1: "use client"
 2: 
 3: import * as React from "react"
 4: import * as PopoverPrimitive from "@radix-ui/react-popover"
 5: 
 6: import { cn } from "@/lib/utils"
 7: 
 8: const Popover = PopoverPrimitive.Root
 9: 
10: const PopoverTrigger = PopoverPrimitive.Trigger
11: 
12: const PopoverAnchor = PopoverPrimitive.Anchor
13: 
14: const PopoverContent = React.forwardRef<
15:   React.ElementRef<typeof PopoverPrimitive.Content>,
16:   React.ComponentPropsWithoutRef<typeof PopoverPrimitive.Content>
17: >(({ className, align = "center", sideOffset = 4, ...props }, ref) => (
18:   <PopoverPrimitive.Portal>
19:     <PopoverPrimitive.Content
20:       ref={ref}
21:       align={align}
22:       sideOffset={sideOffset}
23:       className={cn(
24:         "z-50 w-72 rounded-md border bg-popover p-4 text-popover-foreground shadow-md outline-none data-[state=open]:animate-in data-[state=closed]:animate-out data-[state=closed]:fade-out-0 data-[state=open]:fade-in-0 data-[state=closed]:zoom-out-95 data-[state=open]:zoom-in-95 data-[side=bottom]:slide-in-from-top-2 data-[side=left]:slide-in-from-right-2 data-[side=right]:slide-in-from-left-2 data-[side=top]:slide-in-from-bottom-2 origin-[--radix-popover-content-transform-origin]",
25:         className
26:       )}
27:       {...props}
28:     />
29:   </PopoverPrimitive.Portal>
30: ))
31: PopoverContent.displayName = PopoverPrimitive.Content.displayName
32: 
33: export { Popover, PopoverTrigger, PopoverContent, PopoverAnchor }
````

## File: components/examples/ui/progress.tsx
````typescript
 1: import * as React from "react"
 2: import * as ProgressPrimitive from "@radix-ui/react-progress"
 3: 
 4: import { cn } from "@/lib/utils"
 5: 
 6: const Progress = React.forwardRef<
 7:   React.ElementRef<typeof ProgressPrimitive.Root>,
 8:   React.ComponentPropsWithoutRef<typeof ProgressPrimitive.Root>
 9: >(({ className, value, ...props }, ref) => (
10:   <ProgressPrimitive.Root
11:     ref={ref}
12:     className={cn(
13:       "relative h-2 w-full overflow-hidden rounded-full bg-primary/20",
14:       className
15:     )}
16:     {...props}
17:   >
18:     <ProgressPrimitive.Indicator
19:       className="h-full w-full flex-1 bg-primary transition-all"
20:       style={{ transform: `translateX(-${100 - (value || 0)}%)` }}
21:     />
22:   </ProgressPrimitive.Root>
23: ))
24: Progress.displayName = ProgressPrimitive.Root.displayName
25: 
26: export { Progress }
````

## File: components/examples/ui/radio-group.tsx
````typescript
 1: import * as React from "react"
 2: import * as RadioGroupPrimitive from "@radix-ui/react-radio-group"
 3: import { Circle } from "lucide-react"
 4: 
 5: import { cn } from "@/lib/utils"
 6: 
 7: const RadioGroup = React.forwardRef<
 8:   React.ElementRef<typeof RadioGroupPrimitive.Root>,
 9:   React.ComponentPropsWithoutRef<typeof RadioGroupPrimitive.Root>
10: >(({ className, ...props }, ref) => {
11:   return (
12:     <RadioGroupPrimitive.Root
13:       className={cn("grid gap-2", className)}
14:       {...props}
15:       ref={ref}
16:     />
17:   )
18: })
19: RadioGroup.displayName = RadioGroupPrimitive.Root.displayName
20: 
21: const RadioGroupItem = React.forwardRef<
22:   React.ElementRef<typeof RadioGroupPrimitive.Item>,
23:   React.ComponentPropsWithoutRef<typeof RadioGroupPrimitive.Item>
24: >(({ className, ...props }, ref) => {
25:   return (
26:     <RadioGroupPrimitive.Item
27:       ref={ref}
28:       className={cn(
29:         "aspect-square h-4 w-4 rounded-full border border-primary text-primary shadow focus:outline-none focus-visible:ring-1 focus-visible:ring-ring disabled:cursor-not-allowed disabled:opacity-50",
30:         className
31:       )}
32:       {...props}
33:     >
34:       <RadioGroupPrimitive.Indicator className="flex items-center justify-center">
35:         <Circle className="h-3.5 w-3.5 fill-primary" />
36:       </RadioGroupPrimitive.Indicator>
37:     </RadioGroupPrimitive.Item>
38:   )
39: })
40: RadioGroupItem.displayName = RadioGroupPrimitive.Item.displayName
41: 
42: export { RadioGroup, RadioGroupItem }
````

## File: components/examples/ui/resizable.tsx
````typescript
 1: import { GripVertical } from "lucide-react"
 2: import * as ResizablePrimitive from "react-resizable-panels"
 3: 
 4: import { cn } from "@/lib/utils"
 5: 
 6: const ResizablePanelGroup = ({
 7:   className,
 8:   ...props
 9: }: React.ComponentProps<typeof ResizablePrimitive.PanelGroup>) => (
10:   <ResizablePrimitive.PanelGroup
11:     className={cn(
12:       "flex h-full w-full data-[panel-group-direction=vertical]:flex-col",
13:       className
14:     )}
15:     {...props}
16:   />
17: )
18: 
19: const ResizablePanel = ResizablePrimitive.Panel
20: 
21: const ResizableHandle = ({
22:   withHandle,
23:   className,
24:   ...props
25: }: React.ComponentProps<typeof ResizablePrimitive.PanelResizeHandle> & {
26:   withHandle?: boolean
27: }) => (
28:   <ResizablePrimitive.PanelResizeHandle
29:     className={cn(
30:       "relative flex w-px items-center justify-center bg-border after:absolute after:inset-y-0 after:left-1/2 after:w-1 after:-translate-x-1/2 focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-ring focus-visible:ring-offset-1 data-[panel-group-direction=vertical]:h-px data-[panel-group-direction=vertical]:w-full data-[panel-group-direction=vertical]:after:left-0 data-[panel-group-direction=vertical]:after:h-1 data-[panel-group-direction=vertical]:after:w-full data-[panel-group-direction=vertical]:after:-translate-y-1/2 data-[panel-group-direction=vertical]:after:translate-x-0 [&[data-panel-group-direction=vertical]>div]:rotate-90",
31:       className
32:     )}
33:     {...props}
34:   >
35:     {withHandle && (
36:       <div className="z-10 flex h-4 w-3 items-center justify-center rounded-sm border bg-border">
37:         <GripVertical className="h-2.5 w-2.5" />
38:       </div>
39:     )}
40:   </ResizablePrimitive.PanelResizeHandle>
41: )
42: 
43: export { ResizablePanelGroup, ResizablePanel, ResizableHandle }
````

## File: components/examples/ui/scroll-area.tsx
````typescript
 1: import * as React from "react"
 2: import * as ScrollAreaPrimitive from "@radix-ui/react-scroll-area"
 3: 
 4: import { cn } from "@/lib/utils"
 5: 
 6: const ScrollArea = React.forwardRef<
 7:   React.ElementRef<typeof ScrollAreaPrimitive.Root>,
 8:   React.ComponentPropsWithoutRef<typeof ScrollAreaPrimitive.Root>
 9: >(({ className, children, ...props }, ref) => (
10:   <ScrollAreaPrimitive.Root
11:     ref={ref}
12:     className={cn("relative overflow-hidden", className)}
13:     {...props}
14:   >
15:     <ScrollAreaPrimitive.Viewport className="h-full w-full rounded-[inherit]">
16:       {children}
17:     </ScrollAreaPrimitive.Viewport>
18:     <ScrollBar />
19:     <ScrollAreaPrimitive.Corner />
20:   </ScrollAreaPrimitive.Root>
21: ))
22: ScrollArea.displayName = ScrollAreaPrimitive.Root.displayName
23: 
24: const ScrollBar = React.forwardRef<
25:   React.ElementRef<typeof ScrollAreaPrimitive.ScrollAreaScrollbar>,
26:   React.ComponentPropsWithoutRef<typeof ScrollAreaPrimitive.ScrollAreaScrollbar>
27: >(({ className, orientation = "vertical", ...props }, ref) => (
28:   <ScrollAreaPrimitive.ScrollAreaScrollbar
29:     ref={ref}
30:     orientation={orientation}
31:     className={cn(
32:       "flex touch-none select-none transition-colors",
33:       orientation === "vertical" &&
34:         "h-full w-2.5 border-l border-l-transparent p-[1px]",
35:       orientation === "horizontal" &&
36:         "h-2.5 flex-col border-t border-t-transparent p-[1px]",
37:       className
38:     )}
39:     {...props}
40:   >
41:     <ScrollAreaPrimitive.ScrollAreaThumb className="relative flex-1 rounded-full bg-border" />
42:   </ScrollAreaPrimitive.ScrollAreaScrollbar>
43: ))
44: ScrollBar.displayName = ScrollAreaPrimitive.ScrollAreaScrollbar.displayName
45: 
46: export { ScrollArea, ScrollBar }
````

## File: components/examples/ui/select.tsx
````typescript
  1: import * as React from "react"
  2: import * as SelectPrimitive from "@radix-ui/react-select"
  3: import { Check, ChevronDown, ChevronUp } from "lucide-react"
  4: 
  5: import { cn } from "@/lib/utils"
  6: 
  7: const Select = SelectPrimitive.Root
  8: 
  9: const SelectGroup = SelectPrimitive.Group
 10: 
 11: const SelectValue = SelectPrimitive.Value
 12: 
 13: const SelectTrigger = React.forwardRef<
 14:   React.ElementRef<typeof SelectPrimitive.Trigger>,
 15:   React.ComponentPropsWithoutRef<typeof SelectPrimitive.Trigger>
 16: >(({ className, children, ...props }, ref) => (
 17:   <SelectPrimitive.Trigger
 18:     ref={ref}
 19:     className={cn(
 20:       "flex h-9 w-full items-center justify-between whitespace-nowrap rounded-md border border-input bg-transparent px-3 py-2 text-sm shadow-sm ring-offset-background data-[placeholder]:text-muted-foreground focus:outline-none focus:ring-1 focus:ring-ring disabled:cursor-not-allowed disabled:opacity-50 [&>span]:line-clamp-1",
 21:       className
 22:     )}
 23:     {...props}
 24:   >
 25:     {children}
 26:     <SelectPrimitive.Icon asChild>
 27:       <ChevronDown className="h-4 w-4 opacity-50" />
 28:     </SelectPrimitive.Icon>
 29:   </SelectPrimitive.Trigger>
 30: ))
 31: SelectTrigger.displayName = SelectPrimitive.Trigger.displayName
 32: 
 33: const SelectScrollUpButton = React.forwardRef<
 34:   React.ElementRef<typeof SelectPrimitive.ScrollUpButton>,
 35:   React.ComponentPropsWithoutRef<typeof SelectPrimitive.ScrollUpButton>
 36: >(({ className, ...props }, ref) => (
 37:   <SelectPrimitive.ScrollUpButton
 38:     ref={ref}
 39:     className={cn(
 40:       "flex cursor-default items-center justify-center py-1",
 41:       className
 42:     )}
 43:     {...props}
 44:   >
 45:     <ChevronUp className="h-4 w-4" />
 46:   </SelectPrimitive.ScrollUpButton>
 47: ))
 48: SelectScrollUpButton.displayName = SelectPrimitive.ScrollUpButton.displayName
 49: 
 50: const SelectScrollDownButton = React.forwardRef<
 51:   React.ElementRef<typeof SelectPrimitive.ScrollDownButton>,
 52:   React.ComponentPropsWithoutRef<typeof SelectPrimitive.ScrollDownButton>
 53: >(({ className, ...props }, ref) => (
 54:   <SelectPrimitive.ScrollDownButton
 55:     ref={ref}
 56:     className={cn(
 57:       "flex cursor-default items-center justify-center py-1",
 58:       className
 59:     )}
 60:     {...props}
 61:   >
 62:     <ChevronDown className="h-4 w-4" />
 63:   </SelectPrimitive.ScrollDownButton>
 64: ))
 65: SelectScrollDownButton.displayName =
 66:   SelectPrimitive.ScrollDownButton.displayName
 67: 
 68: const SelectContent = React.forwardRef<
 69:   React.ElementRef<typeof SelectPrimitive.Content>,
 70:   React.ComponentPropsWithoutRef<typeof SelectPrimitive.Content>
 71: >(({ className, children, position = "popper", ...props }, ref) => (
 72:   <SelectPrimitive.Portal>
 73:     <SelectPrimitive.Content
 74:       ref={ref}
 75:       className={cn(
 76:         "relative z-50 max-h-[--radix-select-content-available-height] min-w-[8rem] overflow-y-auto overflow-x-hidden rounded-md border bg-popover text-popover-foreground shadow-md data-[state=open]:animate-in data-[state=closed]:animate-out data-[state=closed]:fade-out-0 data-[state=open]:fade-in-0 data-[state=closed]:zoom-out-95 data-[state=open]:zoom-in-95 data-[side=bottom]:slide-in-from-top-2 data-[side=left]:slide-in-from-right-2 data-[side=right]:slide-in-from-left-2 data-[side=top]:slide-in-from-bottom-2 origin-[--radix-select-content-transform-origin]",
 77:         position === "popper" &&
 78:           "data-[side=bottom]:translate-y-1 data-[side=left]:-translate-x-1 data-[side=right]:translate-x-1 data-[side=top]:-translate-y-1",
 79:         className
 80:       )}
 81:       position={position}
 82:       {...props}
 83:     >
 84:       <SelectScrollUpButton />
 85:       <SelectPrimitive.Viewport
 86:         className={cn(
 87:           "p-1",
 88:           position === "popper" &&
 89:             "h-[var(--radix-select-trigger-height)] w-full min-w-[var(--radix-select-trigger-width)]"
 90:         )}
 91:       >
 92:         {children}
 93:       </SelectPrimitive.Viewport>
 94:       <SelectScrollDownButton />
 95:     </SelectPrimitive.Content>
 96:   </SelectPrimitive.Portal>
 97: ))
 98: SelectContent.displayName = SelectPrimitive.Content.displayName
 99: 
100: const SelectLabel = React.forwardRef<
101:   React.ElementRef<typeof SelectPrimitive.Label>,
102:   React.ComponentPropsWithoutRef<typeof SelectPrimitive.Label>
103: >(({ className, ...props }, ref) => (
104:   <SelectPrimitive.Label
105:     ref={ref}
106:     className={cn("px-2 py-1.5 text-sm font-semibold", className)}
107:     {...props}
108:   />
109: ))
110: SelectLabel.displayName = SelectPrimitive.Label.displayName
111: 
112: const SelectItem = React.forwardRef<
113:   React.ElementRef<typeof SelectPrimitive.Item>,
114:   React.ComponentPropsWithoutRef<typeof SelectPrimitive.Item>
115: >(({ className, children, ...props }, ref) => (
116:   <SelectPrimitive.Item
117:     ref={ref}
118:     className={cn(
119:       "relative flex w-full cursor-default select-none items-center rounded-sm py-1.5 pl-2 pr-8 text-sm outline-none focus:bg-accent focus:text-accent-foreground data-[disabled]:pointer-events-none data-[disabled]:opacity-50",
120:       className
121:     )}
122:     {...props}
123:   >
124:     <span className="absolute right-2 flex h-3.5 w-3.5 items-center justify-center">
125:       <SelectPrimitive.ItemIndicator>
126:         <Check className="h-4 w-4" />
127:       </SelectPrimitive.ItemIndicator>
128:     </span>
129:     <SelectPrimitive.ItemText>{children}</SelectPrimitive.ItemText>
130:   </SelectPrimitive.Item>
131: ))
132: SelectItem.displayName = SelectPrimitive.Item.displayName
133: 
134: const SelectSeparator = React.forwardRef<
135:   React.ElementRef<typeof SelectPrimitive.Separator>,
136:   React.ComponentPropsWithoutRef<typeof SelectPrimitive.Separator>
137: >(({ className, ...props }, ref) => (
138:   <SelectPrimitive.Separator
139:     ref={ref}
140:     className={cn("-mx-1 my-1 h-px bg-muted", className)}
141:     {...props}
142:   />
143: ))
144: SelectSeparator.displayName = SelectPrimitive.Separator.displayName
145: 
146: export {
147:   Select,
148:   SelectGroup,
149:   SelectValue,
150:   SelectTrigger,
151:   SelectContent,
152:   SelectLabel,
153:   SelectItem,
154:   SelectSeparator,
155:   SelectScrollUpButton,
156:   SelectScrollDownButton,
157: }
````

## File: components/examples/ui/separator.tsx
````typescript
 1: "use client"
 2: 
 3: import * as React from "react"
 4: import * as SeparatorPrimitive from "@radix-ui/react-separator"
 5: 
 6: import { cn } from "@/lib/utils"
 7: 
 8: const Separator = React.forwardRef<
 9:   React.ElementRef<typeof SeparatorPrimitive.Root>,
10:   React.ComponentPropsWithoutRef<typeof SeparatorPrimitive.Root>
11: >(
12:   (
13:     { className, orientation = "horizontal", decorative = true, ...props },
14:     ref
15:   ) => (
16:     <SeparatorPrimitive.Root
17:       ref={ref}
18:       decorative={decorative}
19:       orientation={orientation}
20:       className={cn(
21:         "shrink-0 bg-border",
22:         orientation === "horizontal" ? "h-[1px] w-full" : "h-full w-[1px]",
23:         className
24:       )}
25:       {...props}
26:     />
27:   )
28: )
29: Separator.displayName = SeparatorPrimitive.Root.displayName
30: 
31: export { Separator }
````

## File: components/examples/ui/sheet.tsx
````typescript
  1: "use client"
  2: 
  3: import * as React from "react"
  4: import * as SheetPrimitive from "@radix-ui/react-dialog"
  5: import { cva, type VariantProps } from "class-variance-authority"
  6: import { X } from "lucide-react"
  7: 
  8: import { cn } from "@/lib/utils"
  9: 
 10: const Sheet = SheetPrimitive.Root
 11: 
 12: const SheetTrigger = SheetPrimitive.Trigger
 13: 
 14: const SheetClose = SheetPrimitive.Close
 15: 
 16: const SheetPortal = SheetPrimitive.Portal
 17: 
 18: const SheetOverlay = React.forwardRef<
 19:   React.ElementRef<typeof SheetPrimitive.Overlay>,
 20:   React.ComponentPropsWithoutRef<typeof SheetPrimitive.Overlay>
 21: >(({ className, ...props }, ref) => (
 22:   <SheetPrimitive.Overlay
 23:     className={cn(
 24:       "fixed inset-0 z-50 bg-black/80  data-[state=open]:animate-in data-[state=closed]:animate-out data-[state=closed]:fade-out-0 data-[state=open]:fade-in-0",
 25:       className
 26:     )}
 27:     {...props}
 28:     ref={ref}
 29:   />
 30: ))
 31: SheetOverlay.displayName = SheetPrimitive.Overlay.displayName
 32: 
 33: const sheetVariants = cva(
 34:   "fixed z-50 gap-4 bg-background p-6 shadow-lg transition ease-in-out data-[state=closed]:duration-300 data-[state=open]:duration-500 data-[state=open]:animate-in data-[state=closed]:animate-out",
 35:   {
 36:     variants: {
 37:       side: {
 38:         top: "inset-x-0 top-0 border-b data-[state=closed]:slide-out-to-top data-[state=open]:slide-in-from-top",
 39:         bottom:
 40:           "inset-x-0 bottom-0 border-t data-[state=closed]:slide-out-to-bottom data-[state=open]:slide-in-from-bottom",
 41:         left: "inset-y-0 left-0 h-full w-3/4 border-r data-[state=closed]:slide-out-to-left data-[state=open]:slide-in-from-left sm:max-w-sm",
 42:         right:
 43:           "inset-y-0 right-0 h-full w-3/4 border-l data-[state=closed]:slide-out-to-right data-[state=open]:slide-in-from-right sm:max-w-sm",
 44:       },
 45:     },
 46:     defaultVariants: {
 47:       side: "right",
 48:     },
 49:   }
 50: )
 51: 
 52: interface SheetContentProps
 53:   extends React.ComponentPropsWithoutRef<typeof SheetPrimitive.Content>,
 54:     VariantProps<typeof sheetVariants> {}
 55: 
 56: const SheetContent = React.forwardRef<
 57:   React.ElementRef<typeof SheetPrimitive.Content>,
 58:   SheetContentProps
 59: >(({ side = "right", className, children, ...props }, ref) => (
 60:   <SheetPortal>
 61:     <SheetOverlay />
 62:     <SheetPrimitive.Content
 63:       ref={ref}
 64:       className={cn(sheetVariants({ side }), className)}
 65:       {...props}
 66:     >
 67:       <SheetPrimitive.Close className="absolute right-4 top-4 rounded-sm opacity-70 ring-offset-background transition-opacity hover:opacity-100 focus:outline-none focus:ring-2 focus:ring-ring focus:ring-offset-2 disabled:pointer-events-none data-[state=open]:bg-secondary">
 68:         <X className="h-4 w-4" />
 69:         <span className="sr-only">Close</span>
 70:       </SheetPrimitive.Close>
 71:       {children}
 72:     </SheetPrimitive.Content>
 73:   </SheetPortal>
 74: ))
 75: SheetContent.displayName = SheetPrimitive.Content.displayName
 76: 
 77: const SheetHeader = ({
 78:   className,
 79:   ...props
 80: }: React.HTMLAttributes<HTMLDivElement>) => (
 81:   <div
 82:     className={cn(
 83:       "flex flex-col space-y-2 text-center sm:text-left",
 84:       className
 85:     )}
 86:     {...props}
 87:   />
 88: )
 89: SheetHeader.displayName = "SheetHeader"
 90: 
 91: const SheetFooter = ({
 92:   className,
 93:   ...props
 94: }: React.HTMLAttributes<HTMLDivElement>) => (
 95:   <div
 96:     className={cn(
 97:       "flex flex-col-reverse sm:flex-row sm:justify-end sm:space-x-2",
 98:       className
 99:     )}
100:     {...props}
101:   />
102: )
103: SheetFooter.displayName = "SheetFooter"
104: 
105: const SheetTitle = React.forwardRef<
106:   React.ElementRef<typeof SheetPrimitive.Title>,
107:   React.ComponentPropsWithoutRef<typeof SheetPrimitive.Title>
108: >(({ className, ...props }, ref) => (
109:   <SheetPrimitive.Title
110:     ref={ref}
111:     className={cn("text-lg font-semibold text-foreground", className)}
112:     {...props}
113:   />
114: ))
115: SheetTitle.displayName = SheetPrimitive.Title.displayName
116: 
117: const SheetDescription = React.forwardRef<
118:   React.ElementRef<typeof SheetPrimitive.Description>,
119:   React.ComponentPropsWithoutRef<typeof SheetPrimitive.Description>
120: >(({ className, ...props }, ref) => (
121:   <SheetPrimitive.Description
122:     ref={ref}
123:     className={cn("text-sm text-muted-foreground", className)}
124:     {...props}
125:   />
126: ))
127: SheetDescription.displayName = SheetPrimitive.Description.displayName
128: 
129: export {
130:   Sheet,
131:   SheetPortal,
132:   SheetOverlay,
133:   SheetTrigger,
134:   SheetClose,
135:   SheetContent,
136:   SheetHeader,
137:   SheetFooter,
138:   SheetTitle,
139:   SheetDescription,
140: }
````

## File: components/examples/ui/skeleton.tsx
````typescript
 1: import { cn } from "@/lib/utils"
 2: 
 3: function Skeleton({
 4:   className,
 5:   ...props
 6: }: React.HTMLAttributes<HTMLDivElement>) {
 7:   return (
 8:     <div
 9:       className={cn("animate-pulse rounded-md bg-primary/10", className)}
10:       {...props}
11:     />
12:   )
13: }
14: 
15: export { Skeleton }
````

## File: components/examples/ui/slider.tsx
````typescript
 1: import * as React from "react"
 2: import * as SliderPrimitive from "@radix-ui/react-slider"
 3: 
 4: import { cn } from "@/lib/utils"
 5: 
 6: const Slider = React.forwardRef<
 7:   React.ElementRef<typeof SliderPrimitive.Root>,
 8:   React.ComponentPropsWithoutRef<typeof SliderPrimitive.Root>
 9: >(({ className, ...props }, ref) => (
10:   <SliderPrimitive.Root
11:     ref={ref}
12:     className={cn(
13:       "relative flex w-full touch-none select-none items-center",
14:       className
15:     )}
16:     {...props}
17:   >
18:     <SliderPrimitive.Track className="relative h-1.5 w-full grow overflow-hidden rounded-full bg-primary/20">
19:       <SliderPrimitive.Range className="absolute h-full bg-primary" />
20:     </SliderPrimitive.Track>
21:     <SliderPrimitive.Thumb className="block h-4 w-4 rounded-full border border-primary/50 bg-background shadow transition-colors focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-ring disabled:pointer-events-none disabled:opacity-50" />
22:   </SliderPrimitive.Root>
23: ))
24: Slider.displayName = SliderPrimitive.Root.displayName
25: 
26: export { Slider }
````

## File: components/examples/ui/sonner.tsx
````typescript
 1: import { useTheme } from "next-themes"
 2: import { Toaster as Sonner } from "sonner"
 3: 
 4: type ToasterProps = React.ComponentProps<typeof Sonner>
 5: 
 6: const Toaster = ({ ...props }: ToasterProps) => {
 7:   const { theme = "system" } = useTheme()
 8: 
 9:   return (
10:     <Sonner
11:       theme={theme as ToasterProps["theme"]}
12:       className="toaster group"
13:       toastOptions={{
14:         classNames: {
15:           toast:
16:             "group toast group-[.toaster]:bg-background group-[.toaster]:text-foreground group-[.toaster]:border-border group-[.toaster]:shadow-lg",
17:           description: "group-[.toast]:text-muted-foreground",
18:           actionButton:
19:             "group-[.toast]:bg-primary group-[.toast]:text-primary-foreground",
20:           cancelButton:
21:             "group-[.toast]:bg-muted group-[.toast]:text-muted-foreground",
22:         },
23:       }}
24:       {...props}
25:     />
26:   )
27: }
28: 
29: export { Toaster }
````

## File: components/examples/ui/switch.tsx
````typescript
 1: "use client"
 2: 
 3: import * as React from "react"
 4: import * as SwitchPrimitives from "@radix-ui/react-switch"
 5: 
 6: import { cn } from "@/lib/utils"
 7: 
 8: const Switch = React.forwardRef<
 9:   React.ElementRef<typeof SwitchPrimitives.Root>,
10:   React.ComponentPropsWithoutRef<typeof SwitchPrimitives.Root>
11: >(({ className, ...props }, ref) => (
12:   <SwitchPrimitives.Root
13:     className={cn(
14:       "peer inline-flex h-5 w-9 shrink-0 cursor-pointer items-center rounded-full border-2 border-transparent shadow-sm transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring focus-visible:ring-offset-2 focus-visible:ring-offset-background disabled:cursor-not-allowed disabled:opacity-50 data-[state=checked]:bg-primary data-[state=unchecked]:bg-input",
15:       className
16:     )}
17:     {...props}
18:     ref={ref}
19:   >
20:     <SwitchPrimitives.Thumb
21:       className={cn(
22:         "pointer-events-none block h-4 w-4 rounded-full bg-background shadow-lg ring-0 transition-transform data-[state=checked]:translate-x-4 data-[state=unchecked]:translate-x-0"
23:       )}
24:     />
25:   </SwitchPrimitives.Root>
26: ))
27: Switch.displayName = SwitchPrimitives.Root.displayName
28: 
29: export { Switch }
````

## File: components/examples/ui/table.tsx
````typescript
  1: import * as React from "react"
  2: 
  3: import { cn } from "@/lib/utils"
  4: 
  5: const Table = React.forwardRef<
  6:   HTMLTableElement,
  7:   React.HTMLAttributes<HTMLTableElement>
  8: >(({ className, ...props }, ref) => (
  9:   <div className="relative w-full overflow-auto">
 10:     <table
 11:       ref={ref}
 12:       className={cn("w-full caption-bottom text-sm", className)}
 13:       {...props}
 14:     />
 15:   </div>
 16: ))
 17: Table.displayName = "Table"
 18: 
 19: const TableHeader = React.forwardRef<
 20:   HTMLTableSectionElement,
 21:   React.HTMLAttributes<HTMLTableSectionElement>
 22: >(({ className, ...props }, ref) => (
 23:   <thead ref={ref} className={cn("[&_tr]:border-b", className)} {...props} />
 24: ))
 25: TableHeader.displayName = "TableHeader"
 26: 
 27: const TableBody = React.forwardRef<
 28:   HTMLTableSectionElement,
 29:   React.HTMLAttributes<HTMLTableSectionElement>
 30: >(({ className, ...props }, ref) => (
 31:   <tbody
 32:     ref={ref}
 33:     className={cn("[&_tr:last-child]:border-0", className)}
 34:     {...props}
 35:   />
 36: ))
 37: TableBody.displayName = "TableBody"
 38: 
 39: const TableFooter = React.forwardRef<
 40:   HTMLTableSectionElement,
 41:   React.HTMLAttributes<HTMLTableSectionElement>
 42: >(({ className, ...props }, ref) => (
 43:   <tfoot
 44:     ref={ref}
 45:     className={cn(
 46:       "border-t bg-muted/50 font-medium [&>tr]:last:border-b-0",
 47:       className
 48:     )}
 49:     {...props}
 50:   />
 51: ))
 52: TableFooter.displayName = "TableFooter"
 53: 
 54: const TableRow = React.forwardRef<
 55:   HTMLTableRowElement,
 56:   React.HTMLAttributes<HTMLTableRowElement>
 57: >(({ className, ...props }, ref) => (
 58:   <tr
 59:     ref={ref}
 60:     className={cn(
 61:       "border-b transition-colors hover:bg-muted/50 data-[state=selected]:bg-muted",
 62:       className
 63:     )}
 64:     {...props}
 65:   />
 66: ))
 67: TableRow.displayName = "TableRow"
 68: 
 69: const TableHead = React.forwardRef<
 70:   HTMLTableCellElement,
 71:   React.ThHTMLAttributes<HTMLTableCellElement>
 72: >(({ className, ...props }, ref) => (
 73:   <th
 74:     ref={ref}
 75:     className={cn(
 76:       "h-10 px-2 text-left align-middle font-medium text-muted-foreground [&:has([role=checkbox])]:pr-0 [&>[role=checkbox]]:translate-y-[2px]",
 77:       className
 78:     )}
 79:     {...props}
 80:   />
 81: ))
 82: TableHead.displayName = "TableHead"
 83: 
 84: const TableCell = React.forwardRef<
 85:   HTMLTableCellElement,
 86:   React.TdHTMLAttributes<HTMLTableCellElement>
 87: >(({ className, ...props }, ref) => (
 88:   <td
 89:     ref={ref}
 90:     className={cn(
 91:       "p-2 align-middle [&:has([role=checkbox])]:pr-0 [&>[role=checkbox]]:translate-y-[2px]",
 92:       className
 93:     )}
 94:     {...props}
 95:   />
 96: ))
 97: TableCell.displayName = "TableCell"
 98: 
 99: const TableCaption = React.forwardRef<
100:   HTMLTableCaptionElement,
101:   React.HTMLAttributes<HTMLTableCaptionElement>
102: >(({ className, ...props }, ref) => (
103:   <caption
104:     ref={ref}
105:     className={cn("mt-4 text-sm text-muted-foreground", className)}
106:     {...props}
107:   />
108: ))
109: TableCaption.displayName = "TableCaption"
110: 
111: export {
112:   Table,
113:   TableHeader,
114:   TableBody,
115:   TableFooter,
116:   TableHead,
117:   TableRow,
118:   TableCell,
119:   TableCaption,
120: }
````

## File: components/examples/ui/tabs.tsx
````typescript
 1: import * as React from "react"
 2: import * as TabsPrimitive from "@radix-ui/react-tabs"
 3: 
 4: import { cn } from "@/lib/utils"
 5: 
 6: const Tabs = TabsPrimitive.Root
 7: 
 8: const TabsList = React.forwardRef<
 9:   React.ElementRef<typeof TabsPrimitive.List>,
10:   React.ComponentPropsWithoutRef<typeof TabsPrimitive.List>
11: >(({ className, ...props }, ref) => (
12:   <TabsPrimitive.List
13:     ref={ref}
14:     className={cn(
15:       "inline-flex h-9 items-center justify-center rounded-lg bg-muted p-1 text-muted-foreground",
16:       className
17:     )}
18:     {...props}
19:   />
20: ))
21: TabsList.displayName = TabsPrimitive.List.displayName
22: 
23: const TabsTrigger = React.forwardRef<
24:   React.ElementRef<typeof TabsPrimitive.Trigger>,
25:   React.ComponentPropsWithoutRef<typeof TabsPrimitive.Trigger>
26: >(({ className, ...props }, ref) => (
27:   <TabsPrimitive.Trigger
28:     ref={ref}
29:     className={cn(
30:       "inline-flex items-center justify-center whitespace-nowrap rounded-md px-3 py-1 text-sm font-medium ring-offset-background transition-all focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring focus-visible:ring-offset-2 disabled:pointer-events-none disabled:opacity-50 data-[state=active]:bg-background data-[state=active]:text-foreground data-[state=active]:shadow",
31:       className
32:     )}
33:     {...props}
34:   />
35: ))
36: TabsTrigger.displayName = TabsPrimitive.Trigger.displayName
37: 
38: const TabsContent = React.forwardRef<
39:   React.ElementRef<typeof TabsPrimitive.Content>,
40:   React.ComponentPropsWithoutRef<typeof TabsPrimitive.Content>
41: >(({ className, ...props }, ref) => (
42:   <TabsPrimitive.Content
43:     ref={ref}
44:     className={cn(
45:       "mt-2 ring-offset-background focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring focus-visible:ring-offset-2",
46:       className
47:     )}
48:     {...props}
49:   />
50: ))
51: TabsContent.displayName = TabsPrimitive.Content.displayName
52: 
53: export { Tabs, TabsList, TabsTrigger, TabsContent }
````

## File: components/examples/ui/textarea.tsx
````typescript
 1: import * as React from "react"
 2: 
 3: import { cn } from "@/lib/utils"
 4: 
 5: const Textarea = React.forwardRef<
 6:   HTMLTextAreaElement,
 7:   React.ComponentProps<"textarea">
 8: >(({ className, ...props }, ref) => {
 9:   return (
10:     <textarea
11:       className={cn(
12:         "flex min-h-[60px] w-full rounded-md border border-input bg-transparent px-3 py-2 text-base shadow-sm placeholder:text-muted-foreground focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-ring disabled:cursor-not-allowed disabled:opacity-50 md:text-sm",
13:         className
14:       )}
15:       ref={ref}
16:       {...props}
17:     />
18:   )
19: })
20: Textarea.displayName = "Textarea"
21: 
22: export { Textarea }
````

## File: components/examples/ui/toast.tsx
````typescript
  1: "use client"
  2: 
  3: import * as React from "react"
  4: import * as ToastPrimitives from "@radix-ui/react-toast"
  5: import { cva, type VariantProps } from "class-variance-authority"
  6: import { X } from "lucide-react"
  7: 
  8: import { cn } from "@/lib/utils"
  9: 
 10: const ToastProvider = ToastPrimitives.Provider
 11: 
 12: const ToastViewport = React.forwardRef<
 13:   React.ElementRef<typeof ToastPrimitives.Viewport>,
 14:   React.ComponentPropsWithoutRef<typeof ToastPrimitives.Viewport>
 15: >(({ className, ...props }, ref) => (
 16:   <ToastPrimitives.Viewport
 17:     ref={ref}
 18:     className={cn(
 19:       "fixed top-0 z-[100] flex max-h-screen w-full flex-col-reverse p-4 sm:bottom-0 sm:right-0 sm:top-auto sm:flex-col md:max-w-[420px]",
 20:       className
 21:     )}
 22:     {...props}
 23:   />
 24: ))
 25: ToastViewport.displayName = ToastPrimitives.Viewport.displayName
 26: 
 27: const toastVariants = cva(
 28:   "group pointer-events-auto relative flex w-full items-center justify-between space-x-2 overflow-hidden rounded-md border p-4 pr-6 shadow-lg transition-all data-[swipe=cancel]:translate-x-0 data-[swipe=end]:translate-x-[var(--radix-toast-swipe-end-x)] data-[swipe=move]:translate-x-[var(--radix-toast-swipe-move-x)] data-[swipe=move]:transition-none data-[state=open]:animate-in data-[state=closed]:animate-out data-[swipe=end]:animate-out data-[state=closed]:fade-out-80 data-[state=closed]:slide-out-to-right-full data-[state=open]:slide-in-from-top-full data-[state=open]:sm:slide-in-from-bottom-full",
 29:   {
 30:     variants: {
 31:       variant: {
 32:         default: "border bg-background text-foreground",
 33:         destructive:
 34:           "destructive group border-destructive bg-destructive text-destructive-foreground",
 35:       },
 36:     },
 37:     defaultVariants: {
 38:       variant: "default",
 39:     },
 40:   }
 41: )
 42: 
 43: const Toast = React.forwardRef<
 44:   React.ElementRef<typeof ToastPrimitives.Root>,
 45:   React.ComponentPropsWithoutRef<typeof ToastPrimitives.Root> &
 46:     VariantProps<typeof toastVariants>
 47: >(({ className, variant, ...props }, ref) => {
 48:   return (
 49:     <ToastPrimitives.Root
 50:       ref={ref}
 51:       className={cn(toastVariants({ variant }), className)}
 52:       {...props}
 53:     />
 54:   )
 55: })
 56: Toast.displayName = ToastPrimitives.Root.displayName
 57: 
 58: const ToastAction = React.forwardRef<
 59:   React.ElementRef<typeof ToastPrimitives.Action>,
 60:   React.ComponentPropsWithoutRef<typeof ToastPrimitives.Action>
 61: >(({ className, ...props }, ref) => (
 62:   <ToastPrimitives.Action
 63:     ref={ref}
 64:     className={cn(
 65:       "inline-flex h-8 shrink-0 items-center justify-center rounded-md border bg-transparent px-3 text-sm font-medium transition-colors hover:bg-secondary focus:outline-none focus:ring-1 focus:ring-ring disabled:pointer-events-none disabled:opacity-50 group-[.destructive]:border-muted/40 group-[.destructive]:hover:border-destructive/30 group-[.destructive]:hover:bg-destructive group-[.destructive]:hover:text-destructive-foreground group-[.destructive]:focus:ring-destructive",
 66:       className
 67:     )}
 68:     {...props}
 69:   />
 70: ))
 71: ToastAction.displayName = ToastPrimitives.Action.displayName
 72: 
 73: const ToastClose = React.forwardRef<
 74:   React.ElementRef<typeof ToastPrimitives.Close>,
 75:   React.ComponentPropsWithoutRef<typeof ToastPrimitives.Close>
 76: >(({ className, ...props }, ref) => (
 77:   <ToastPrimitives.Close
 78:     ref={ref}
 79:     className={cn(
 80:       "absolute right-1 top-1 rounded-md p-1 text-foreground/50 opacity-0 transition-opacity hover:text-foreground focus:opacity-100 focus:outline-none focus:ring-1 group-hover:opacity-100 group-[.destructive]:text-red-300 group-[.destructive]:hover:text-red-50 group-[.destructive]:focus:ring-red-400 group-[.destructive]:focus:ring-offset-red-600",
 81:       className
 82:     )}
 83:     toast-close=""
 84:     {...props}
 85:   >
 86:     <X className="h-4 w-4" />
 87:   </ToastPrimitives.Close>
 88: ))
 89: ToastClose.displayName = ToastPrimitives.Close.displayName
 90: 
 91: const ToastTitle = React.forwardRef<
 92:   React.ElementRef<typeof ToastPrimitives.Title>,
 93:   React.ComponentPropsWithoutRef<typeof ToastPrimitives.Title>
 94: >(({ className, ...props }, ref) => (
 95:   <ToastPrimitives.Title
 96:     ref={ref}
 97:     className={cn("text-sm font-semibold [&+div]:text-xs", className)}
 98:     {...props}
 99:   />
100: ))
101: ToastTitle.displayName = ToastPrimitives.Title.displayName
102: 
103: const ToastDescription = React.forwardRef<
104:   React.ElementRef<typeof ToastPrimitives.Description>,
105:   React.ComponentPropsWithoutRef<typeof ToastPrimitives.Description>
106: >(({ className, ...props }, ref) => (
107:   <ToastPrimitives.Description
108:     ref={ref}
109:     className={cn("text-sm opacity-90", className)}
110:     {...props}
111:   />
112: ))
113: ToastDescription.displayName = ToastPrimitives.Description.displayName
114: 
115: type ToastProps = React.ComponentPropsWithoutRef<typeof Toast>
116: 
117: type ToastActionElement = React.ReactElement<typeof ToastAction>
118: 
119: export {
120:   type ToastProps,
121:   type ToastActionElement,
122:   ToastProvider,
123:   ToastViewport,
124:   Toast,
125:   ToastTitle,
126:   ToastDescription,
127:   ToastClose,
128:   ToastAction,
129: }
````

## File: components/examples/ui/toaster.tsx
````typescript
 1: "use client"
 2: 
 3: import { useToast } from "@/hooks/use-toast"
 4: import {
 5:   Toast,
 6:   ToastClose,
 7:   ToastDescription,
 8:   ToastProvider,
 9:   ToastTitle,
10:   ToastViewport,
11: } from "@/components/ui/toast"
12: 
13: export function Toaster() {
14:   const { toasts } = useToast()
15: 
16:   return (
17:     <ToastProvider>
18:       {toasts.map(function ({ id, title, description, action, ...props }) {
19:         return (
20:           <Toast key={id} {...props}>
21:             <div className="grid gap-1">
22:               {title && <ToastTitle>{title}</ToastTitle>}
23:               {description && (
24:                 <ToastDescription>{description}</ToastDescription>
25:               )}
26:             </div>
27:             {action}
28:             <ToastClose />
29:           </Toast>
30:         )
31:       })}
32:       <ToastViewport />
33:     </ToastProvider>
34:   )
35: }
````

## File: components/examples/ui/toggle-group.tsx
````typescript
 1: import * as React from "react"
 2: import * as ToggleGroupPrimitive from "@radix-ui/react-toggle-group"
 3: import { type VariantProps } from "class-variance-authority"
 4: 
 5: import { cn } from "@/lib/utils"
 6: import { toggleVariants } from "@/components/ui/toggle"
 7: 
 8: const ToggleGroupContext = React.createContext<
 9:   VariantProps<typeof toggleVariants>
10: >({
11:   size: "default",
12:   variant: "default",
13: })
14: 
15: const ToggleGroup = React.forwardRef<
16:   React.ElementRef<typeof ToggleGroupPrimitive.Root>,
17:   React.ComponentPropsWithoutRef<typeof ToggleGroupPrimitive.Root> &
18:     VariantProps<typeof toggleVariants>
19: >(({ className, variant, size, children, ...props }, ref) => (
20:   <ToggleGroupPrimitive.Root
21:     ref={ref}
22:     className={cn("flex items-center justify-center gap-1", className)}
23:     {...props}
24:   >
25:     <ToggleGroupContext.Provider value={{ variant, size }}>
26:       {children}
27:     </ToggleGroupContext.Provider>
28:   </ToggleGroupPrimitive.Root>
29: ))
30: 
31: ToggleGroup.displayName = ToggleGroupPrimitive.Root.displayName
32: 
33: const ToggleGroupItem = React.forwardRef<
34:   React.ElementRef<typeof ToggleGroupPrimitive.Item>,
35:   React.ComponentPropsWithoutRef<typeof ToggleGroupPrimitive.Item> &
36:     VariantProps<typeof toggleVariants>
37: >(({ className, children, variant, size, ...props }, ref) => {
38:   const context = React.useContext(ToggleGroupContext)
39: 
40:   return (
41:     <ToggleGroupPrimitive.Item
42:       ref={ref}
43:       className={cn(
44:         toggleVariants({
45:           variant: context.variant || variant,
46:           size: context.size || size,
47:         }),
48:         className
49:       )}
50:       {...props}
51:     >
52:       {children}
53:     </ToggleGroupPrimitive.Item>
54:   )
55: })
56: 
57: ToggleGroupItem.displayName = ToggleGroupPrimitive.Item.displayName
58: 
59: export { ToggleGroup, ToggleGroupItem }
````

## File: components/examples/ui/toggle.tsx
````typescript
 1: import * as React from "react"
 2: import * as TogglePrimitive from "@radix-ui/react-toggle"
 3: import { cva, type VariantProps } from "class-variance-authority"
 4: 
 5: import { cn } from "@/lib/utils"
 6: 
 7: const toggleVariants = cva(
 8:   "inline-flex items-center justify-center gap-2 rounded-md text-sm font-medium transition-colors hover:bg-muted hover:text-muted-foreground focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-ring disabled:pointer-events-none disabled:opacity-50 data-[state=on]:bg-accent data-[state=on]:text-accent-foreground [&_svg]:pointer-events-none [&_svg]:size-4 [&_svg]:shrink-0",
 9:   {
10:     variants: {
11:       variant: {
12:         default: "bg-transparent",
13:         outline:
14:           "border border-input bg-transparent shadow-sm hover:bg-accent hover:text-accent-foreground",
15:       },
16:       size: {
17:         default: "h-9 px-2 min-w-9",
18:         sm: "h-8 px-1.5 min-w-8",
19:         lg: "h-10 px-2.5 min-w-10",
20:       },
21:     },
22:     defaultVariants: {
23:       variant: "default",
24:       size: "default",
25:     },
26:   }
27: )
28: 
29: const Toggle = React.forwardRef<
30:   React.ElementRef<typeof TogglePrimitive.Root>,
31:   React.ComponentPropsWithoutRef<typeof TogglePrimitive.Root> &
32:     VariantProps<typeof toggleVariants>
33: >(({ className, variant, size, ...props }, ref) => (
34:   <TogglePrimitive.Root
35:     ref={ref}
36:     className={cn(toggleVariants({ variant, size, className }))}
37:     {...props}
38:   />
39: ))
40: 
41: Toggle.displayName = TogglePrimitive.Root.displayName
42: 
43: export { Toggle, toggleVariants }
````

## File: components/examples/ui/tooltip.tsx
````typescript
 1: import * as React from "react"
 2: import * as TooltipPrimitive from "@radix-ui/react-tooltip"
 3: 
 4: import { cn } from "@/lib/utils"
 5: 
 6: const TooltipProvider = TooltipPrimitive.Provider
 7: 
 8: const Tooltip = TooltipPrimitive.Root
 9: 
10: const TooltipTrigger = TooltipPrimitive.Trigger
11: 
12: const TooltipContent = React.forwardRef<
13:   React.ElementRef<typeof TooltipPrimitive.Content>,
14:   React.ComponentPropsWithoutRef<typeof TooltipPrimitive.Content>
15: >(({ className, sideOffset = 4, ...props }, ref) => (
16:   <TooltipPrimitive.Portal>
17:     <TooltipPrimitive.Content
18:       ref={ref}
19:       sideOffset={sideOffset}
20:       className={cn(
21:         "z-50 overflow-hidden rounded-md bg-primary px-3 py-1.5 text-xs text-primary-foreground animate-in fade-in-0 zoom-in-95 data-[state=closed]:animate-out data-[state=closed]:fade-out-0 data-[state=closed]:zoom-out-95 data-[side=bottom]:slide-in-from-top-2 data-[side=left]:slide-in-from-right-2 data-[side=right]:slide-in-from-left-2 data-[side=top]:slide-in-from-bottom-2 origin-[--radix-tooltip-content-transform-origin]",
22:         className
23:       )}
24:       {...props}
25:     />
26:   </TooltipPrimitive.Portal>
27: ))
28: TooltipContent.displayName = TooltipPrimitive.Content.displayName
29: 
30: export { Tooltip, TooltipTrigger, TooltipContent, TooltipProvider }
````

## File: components/guides/building-components/references/accessibility.mdx
````markdown
  1: ---
  2: title: Accessibility
  3: description: Building components that are usable by everyone, including users with disabilities who rely on assistive technologies.
  4: type: guide
  5: summary: Semantic HTML, keyboard navigation, ARIA patterns, focus management, color contrast, and common accessibility pitfalls.
  6: prerequisites:
  7:   - /definitions
  8:   - /composition
  9: related:
 10:   - /data-attributes
 11:   - /types
 12: ---
 13: 
 14: Accessibility (a11y) is not an optional feature—it's a fundamental requirement for modern web components. Every component must be usable by everyone, including people with visual, motor, auditory, or cognitive disabilities.
 15: 
 16: This guide is a non-exhaustive list of accessibility principles and patterns that you should follow when building components. It's not a comprehensive guide, but it should give you a sense of the types of issues you should be aware of.
 17: 
 18: If you use a linter with strong accessibility rules like [Ultracite](https://www.ultracite.ai), these types of issues will likely be caught automatically, but it's still important to understand the principles.
 19: 
 20: ## Core Principles
 21: 
 22: ### 1. Semantic HTML First
 23: 
 24: Always start with the most appropriate HTML element. Semantic HTML provides built-in accessibility features that custom implementations often miss.
 25: 
 26: ```tsx
 27: // ❌ Don't reinvent the wheel
 28: <div onClick={handleClick} className="button">
 29:   Click me
 30: </div>
 31: 
 32: // ✅ Use semantic elements
 33: <button onClick={handleClick}>
 34:   Click me
 35: </button>
 36: ```
 37: 
 38: Semantic elements come with proper role announcements, keyboard interaction, focus management, and form participation.
 39: 
 40: ### 2. Keyboard Navigation
 41: 
 42: Every interactive element must be keyboard accessible. Users should be able to navigate, activate, and interact with all functionality using only a keyboard.
 43: 
 44: ```tsx
 45: // ✅ Complete keyboard support
 46: function Menu() {
 47:   const handleKeyDown = (e: React.KeyboardEvent) => {
 48:     switch (e.key) {
 49:       case "ArrowDown":
 50:         focusNextItem();
 51:         break;
 52:       case "ArrowUp":
 53:         focusPreviousItem();
 54:         break;
 55:       case "Home":
 56:         focusFirstItem();
 57:         break;
 58:       case "End":
 59:         focusLastItem();
 60:         break;
 61:       case "Escape":
 62:         closeMenu();
 63:         break;
 64:     }
 65:   };
 66: 
 67:   return (
 68:     <div role="menu" onKeyDown={handleKeyDown}>
 69:       {/* menu items */}
 70:     </div>
 71:   );
 72: }
 73: ```
 74: 
 75: ### 3. Screen Reader Support
 76: 
 77: Ensure all content and interactions are announced properly to screen readers using ARIA attributes when necessary.
 78: 
 79: ```tsx
 80: // ✅ Proper ARIA labeling
 81: <nav aria-label="Main navigation">
 82:   <ul>
 83:     <li><a href="/" aria-current="page">Home</a></li>
 84:     <li><a href="/about">About</a></li>
 85:   </ul>
 86: </nav>
 87: 
 88: // ✅ Dynamic content announcements
 89: <div aria-live="polite" aria-atomic="true">
 90:   {isLoading && <span>Loading results...</span>}
 91:   {results && <span>{results.length} results found</span>}
 92: </div>
 93: ```
 94: 
 95: ### 4. Visual Accessibility
 96: 
 97: Support users with visual impairments through proper contrast, focus indicators, and responsive text sizing.
 98: 
 99: ```css
100: /* ✅ Visible focus indicators */
101: button:focus-visible {
102:   outline: 2px solid var(--color-focus);
103:   outline-offset: 2px;
104: }
105: 
106: /* ✅ Sufficient color contrast (4.5:1 for normal text, 3:1 for large text) */
107: .text {
108:   color: #333; /* Against white: 12.6:1 ratio */
109:   background: white;
110: }
111: 
112: /* ✅ Responsive text sizing */
113: .text {
114:   font-size: 1rem; /* Respects user preferences */
115: }
116: ```
117: 
118: ## ARIA Patterns
119: 
120: ### Understanding ARIA
121: 
122: ARIA (Accessible Rich Internet Applications) provides semantic information about elements to assistive technologies. Use ARIA to enhance, not replace, semantic HTML.
123: 
124: It has a few rules that you should follow:
125: 
126: 1. Don't use ARIA if you can use semantic HTML
127: 2. Don't change native semantics unless necessary
128: 3. All interactive elements must be keyboard accessible
129: 4. Don't hide focusable elements from assistive technologies
130: 5. All interactive elements must have accessible names
131: 
132: ### Common ARIA Attributes
133: 
134: #### Roles
135: 
136: Define what an element is:
137: 
138: ```tsx
139: // Widget roles
140: <div role="button" tabIndex={0} onClick={handleClick}>
141:   Custom Button
142: </div>
143: 
144: // Landmark roles
145: <div role="navigation" aria-label="Breadcrumb">
146:   {/* breadcrumb items */}
147: </div>
148: 
149: // Live region roles
150: <div role="alert">
151:   Error: Invalid email address
152: </div>
153: ```
154: 
155: #### States
156: 
157: Describe the current state of an element:
158: 
159: ```tsx
160: // Checked state
161: <div
162:   role="checkbox"
163:   aria-checked={isChecked}
164:   tabIndex={0}
165: >
166:   Accept terms
167: </div>
168: 
169: // Expanded state
170: <button
171:   aria-expanded={isOpen}
172:   aria-controls="panel-1"
173: >
174:   Toggle Panel
175: </button>
176: <div id="panel-1" hidden={!isOpen}>
177:   Panel content
178: </div>
179: 
180: // Selected state
181: <li
182:   role="option"
183:   aria-selected={isSelected}
184: >
185:   Option 1
186: </li>
187: ```
188: 
189: #### Properties
190: 
191: Provide additional information:
192: 
193: ```tsx
194: // Labels and descriptions
195: <input
196:   aria-label="Search"
197:   aria-describedby="search-help"
198:   type="search"
199: />
200: <span id="search-help">Press Enter to search</span>
201: 
202: // Relationships
203: <button aria-controls="modal-1">Open Modal</button>
204: <div id="modal-1" role="dialog">{/* modal content */}</div>
205: 
206: // Required and invalid
207: <input
208:   aria-required="true"
209:   aria-invalid={hasError}
210:   aria-errormessage="email-error"
211: />
212: <span id="email-error">Please enter a valid email</span>
213: ```
214: 
215: ## Component Patterns
216: 
217: ### Modal/Dialog
218: 
219: Modals require careful focus management and keyboard trapping:
220: 
221: ```tsx
222: function Modal({ isOpen, onClose, children }) {
223:   const modalRef = useRef<HTMLDivElement>(null);
224:   const previousFocus = useRef<HTMLElement | null>(null);
225: 
226:   useEffect(() => {
227:     if (isOpen) {
228:       // Store current focus
229:       previousFocus.current = document.activeElement as HTMLElement;
230: 
231:       // Focus first focusable element in modal
232:       const firstFocusable = modalRef.current?.querySelector<HTMLElement>(
233:         'button, [href], input, select, textarea, [tabindex]:not([tabindex="-1"])',
234:       );
235:       firstFocusable?.focus();
236: 
237:       // Prevent body scroll
238:       document.body.style.overflow = "hidden";
239:     } else {
240:       // Restore focus
241:       previousFocus.current?.focus();
242:       document.body.style.overflow = "";
243:     }
244: 
245:     return () => {
246:       document.body.style.overflow = "";
247:     };
248:   }, [isOpen]);
249: 
250:   const handleKeyDown = (e: React.KeyboardEvent) => {
251:     if (e.key === "Escape") {
252:       onClose();
253:     }
254: 
255:     if (e.key === "Tab") {
256:       // Trap focus within modal
257:       const focusables = modalRef.current?.querySelectorAll<HTMLElement>(
258:         'button, [href], input, select, textarea, [tabindex]:not([tabindex="-1"])',
259:       );
260: 
261:       if (focusables && focusables.length > 0) {
262:         const firstFocusable = focusables[0];
263:         const lastFocusable = focusables[focusables.length - 1];
264: 
265:         if (e.shiftKey && document.activeElement === firstFocusable) {
266:           e.preventDefault();
267:           lastFocusable.focus();
268:         } else if (!e.shiftKey && document.activeElement === lastFocusable) {
269:           e.preventDefault();
270:           firstFocusable.focus();
271:         }
272:       }
273:     }
274:   };
275: 
276:   if (!isOpen) return null;
277: 
278:   return (
279:     <div
280:       role="dialog"
281:       aria-modal="true"
282:       aria-labelledby="modal-title"
283:       ref={modalRef}
284:       onKeyDown={handleKeyDown}
285:       className="modal"
286:     >
287:       <button
288:         onClick={onClose}
289:         aria-label="Close dialog"
290:         className="close-button"
291:       >
292:         ×
293:       </button>
294:       {children}
295:     </div>
296:   );
297: }
298: ```
299: 
300: ### Dropdown Menu
301: 
302: Dropdowns need proper ARIA attributes and keyboard navigation:
303: 
304: ```tsx
305: function DropdownMenu({ items }) {
306:   const [isOpen, setIsOpen] = useState(false);
307:   const [selectedIndex, setSelectedIndex] = useState(-1);
308:   const menuRef = useRef<HTMLUListElement>(null);
309: 
310:   const handleKeyDown = (e: React.KeyboardEvent) => {
311:     switch (e.key) {
312:       case "ArrowDown":
313:         e.preventDefault();
314:         if (!isOpen) {
315:           setIsOpen(true);
316:           setSelectedIndex(0);
317:         } else {
318:           setSelectedIndex((prev) => (prev < items.length - 1 ? prev + 1 : 0));
319:         }
320:         break;
321: 
322:       case "ArrowUp":
323:         e.preventDefault();
324:         if (isOpen) {
325:           setSelectedIndex((prev) => (prev > 0 ? prev - 1 : items.length - 1));
326:         }
327:         break;
328: 
329:       case "Enter":
330:       case " ":
331:         e.preventDefault();
332:         if (!isOpen) {
333:           setIsOpen(true);
334:         } else if (selectedIndex >= 0) {
335:           items[selectedIndex].onClick();
336:           setIsOpen(false);
337:         }
338:         break;
339: 
340:       case "Escape":
341:         setIsOpen(false);
342:         setSelectedIndex(-1);
343:         break;
344:     }
345:   };
346: 
347:   return (
348:     <div className="dropdown">
349:       <button
350:         aria-haspopup="true"
351:         aria-expanded={isOpen}
352:         aria-controls="dropdown-menu"
353:         onKeyDown={handleKeyDown}
354:         onClick={() => setIsOpen(!isOpen)}
355:       >
356:         Menu
357:       </button>
358: 
359:       {isOpen && (
360:         <ul
361:           id="dropdown-menu"
362:           role="menu"
363:           ref={menuRef}
364:           onKeyDown={handleKeyDown}
365:         >
366:           {items.map((item, index) => (
367:             <li
368:               key={item.id}
369:               role="menuitem"
370:               tabIndex={-1}
371:               aria-selected={index === selectedIndex}
372:               onClick={() => {
373:                 item.onClick();
374:                 setIsOpen(false);
375:               }}
376:             >
377:               {item.label}
378:             </li>
379:           ))}
380:         </ul>
381:       )}
382:     </div>
383:   );
384: }
385: ```
386: 
387: ### Tabs
388: 
389: Tab interfaces require specific ARIA patterns and keyboard navigation:
390: 
391: ```tsx
392: function Tabs({ tabs, defaultTab = 0 }) {
393:   const [activeTab, setActiveTab] = useState(defaultTab);
394: 
395:   const handleKeyDown = (e: React.KeyboardEvent, index: number) => {
396:     let newIndex = index;
397: 
398:     switch (e.key) {
399:       case "ArrowLeft":
400:         newIndex = index > 0 ? index - 1 : tabs.length - 1;
401:         break;
402:       case "ArrowRight":
403:         newIndex = index < tabs.length - 1 ? index + 1 : 0;
404:         break;
405:       case "Home":
406:         newIndex = 0;
407:         break;
408:       case "End":
409:         newIndex = tabs.length - 1;
410:         break;
411:       default:
412:         return;
413:     }
414: 
415:     e.preventDefault();
416:     setActiveTab(newIndex);
417: 
418:     // Focus the newly selected tab
419:     const tabElement = document.getElementById(`tab-${newIndex}`);
420:     tabElement?.focus();
421:   };
422: 
423:   return (
424:     <div className="tabs">
425:       <div role="tablist" aria-label="Tabs">
426:         {tabs.map((tab, index) => (
427:           <button
428:             key={tab.id}
429:             id={`tab-${index}`}
430:             role="tab"
431:             aria-selected={activeTab === index}
432:             aria-controls={`panel-${index}`}
433:             tabIndex={activeTab === index ? 0 : -1}
434:             onClick={() => setActiveTab(index)}
435:             onKeyDown={(e) => handleKeyDown(e, index)}
436:           >
437:             {tab.label}
438:           </button>
439:         ))}
440:       </div>
441: 
442:       {tabs.map((tab, index) => (
443:         <div
444:           key={tab.id}
445:           id={`panel-${index}`}
446:           role="tabpanel"
447:           aria-labelledby={`tab-${index}`}
448:           hidden={activeTab !== index}
449:           tabIndex={0}
450:         >
451:           {tab.content}
452:         </div>
453:       ))}
454:     </div>
455:   );
456: }
457: ```
458: 
459: ### Forms
460: 
461: Forms need clear labels, error messages, and validation feedback:
462: 
463: ```tsx
464: function AccessibleForm() {
465:   const [errors, setErrors] = useState({});
466: 
467:   return (
468:     <form aria-label="Contact form">
469:       <div className="form-group">
470:         <label htmlFor="email">
471:           Email Address
472:           <span aria-label="required">*</span>
473:         </label>
474:         <input
475:           id="email"
476:           type="email"
477:           aria-required="true"
478:           aria-invalid={!!errors.email}
479:           aria-describedby={errors.email ? "email-error" : "email-help"}
480:         />
481:         <span id="email-help" className="help-text">
482:           We'll never share your email
483:         </span>
484:         {errors.email && (
485:           <span id="email-error" role="alert" className="error">
486:             {errors.email}
487:           </span>
488:         )}
489:       </div>
490: 
491:       <fieldset>
492:         <legend>Notification Preferences</legend>
493:         <div>
494:           <input
495:             id="notify-email"
496:             type="checkbox"
497:             name="notifications"
498:             value="email"
499:           />
500:           <label htmlFor="notify-email">Email notifications</label>
501:         </div>
502:         <div>
503:           <input
504:             id="notify-sms"
505:             type="checkbox"
506:             name="notifications"
507:             value="sms"
508:           />
509:           <label htmlFor="notify-sms">SMS notifications</label>
510:         </div>
511:       </fieldset>
512: 
513:       <button type="submit">Submit</button>
514:     </form>
515:   );
516: }
517: ```
518: 
519: ## Focus Management
520: 
521: ### Focus Visible
522: 
523: Show focus indicators only for keyboard navigation:
524: 
525: ```css
526: /* Remove default outline */
527: *:focus {
528:   outline: none;
529: }
530: 
531: /* Show outline only for keyboard focus */
532: *:focus-visible {
533:   outline: 2px solid var(--color-focus);
534:   outline-offset: 2px;
535: }
536: 
537: /* Custom focus styles for specific components */
538: .button:focus-visible {
539:   box-shadow: 0 0 0 3px rgba(66, 153, 225, 0.5);
540: }
541: ```
542: 
543: ### Focus Trapping
544: 
545: Keep focus within a specific region:
546: 
547: ```tsx
548: function useFocusTrap(ref: React.RefObject<HTMLElement>, isActive: boolean) {
549:   useEffect(() => {
550:     if (!isActive || !ref.current) return;
551: 
552:     const element = ref.current;
553:     const focusableSelector =
554:       'a[href], button, textarea, input[type="text"], input[type="radio"], input[type="checkbox"], select, [tabindex]:not([tabindex="-1"])';
555: 
556:     const focusableElements =
557:       element.querySelectorAll<HTMLElement>(focusableSelector);
558:     const firstFocusable = focusableElements[0];
559:     const lastFocusable = focusableElements[focusableElements.length - 1];
560: 
561:     const handleTabKey = (e: KeyboardEvent) => {
562:       if (e.key !== "Tab") return;
563: 
564:       if (e.shiftKey) {
565:         if (document.activeElement === firstFocusable) {
566:           e.preventDefault();
567:           lastFocusable?.focus();
568:         }
569:       } else {
570:         if (document.activeElement === lastFocusable) {
571:           e.preventDefault();
572:           firstFocusable?.focus();
573:         }
574:       }
575:     };
576: 
577:     element.addEventListener("keydown", handleTabKey);
578:     firstFocusable?.focus();
579: 
580:     return () => {
581:       element.removeEventListener("keydown", handleTabKey);
582:     };
583:   }, [ref, isActive]);
584: }
585: ```
586: 
587: ### Focus Restoration
588: 
589: Return focus to the appropriate element after interactions:
590: 
591: ```tsx
592: function useRestoreFocus() {
593:   const previousFocus = useRef<HTMLElement | null>(null);
594: 
595:   const saveFocus = () => {
596:     previousFocus.current = document.activeElement as HTMLElement;
597:   };
598: 
599:   const restoreFocus = () => {
600:     previousFocus.current?.focus();
601:   };
602: 
603:   return { saveFocus, restoreFocus };
604: }
605: ```
606: 
607: ## Live Regions
608: 
609: Announce dynamic content changes to screen readers:
610: 
611: ### Status Messages
612: 
613: ```tsx
614: // Polite announcement (waits for screen reader to finish)
615: <div role="status" aria-live="polite">
616:   {savedMessage && "Settings saved successfully"}
617: </div>
618: 
619: // Assertive announcement (interrupts screen reader)
620: <div role="alert" aria-live="assertive">
621:   {errorMessage && `Error: ${errorMessage}`}
622: </div>
623: 
624: // Loading states
625: <div aria-live="polite" aria-busy={isLoading}>
626:   {isLoading ? "Loading..." : `${items.length} items loaded`}
627: </div>
628: ```
629: 
630: ### Progress Indicators
631: 
632: ```tsx
633: function ProgressBar({ value, max = 100 }) {
634:   return (
635:     <div
636:       role="progressbar"
637:       aria-valuenow={value}
638:       aria-valuemin={0}
639:       aria-valuemax={max}
640:       aria-label="Upload progress"
641:     >
642:       <div
643:         className="progress-fill"
644:         style={{ width: `${(value / max) * 100}%` }}
645:       />
646:       <span className="sr-only">
647:         {Math.round((value / max) * 100)}% complete
648:       </span>
649:     </div>
650:   );
651: }
652: ```
653: 
654: ## Color and Contrast
655: 
656: ### Contrast Requirements
657: 
658: Follow WCAG guidelines for color contrast:
659: 
660: ```css
661: /* Normal text (< 18pt or < 14pt bold) */
662: .text {
663:   color: #595959; /* 7:1 ratio against white */
664:   background: white;
665: }
666: 
667: /* Large text (≥ 18pt or ≥ 14pt bold) */
668: .heading {
669:   color: #767676; /* 4.5:1 ratio against white */
670:   font-size: 1.5rem;
671:   font-weight: bold;
672: }
673: 
674: /* Non-text elements (icons, borders) */
675: .icon {
676:   color: #949494; /* 3:1 ratio against white */
677: }
678: ```
679: 
680: ### Color Independence
681: 
682: Never convey information through color alone:
683: 
684: ```tsx
685: // ❌ Color only
686: <span className="text-red-500">Error</span>
687: 
688: // ✅ Color with text/icon
689: <span className="text-red-500">
690:   <ErrorIcon aria-hidden="true" />
691:   <span>Error: Invalid input</span>
692: </span>
693: 
694: // ✅ Multiple indicators
695: <input
696:   className={hasError ? 'border-red-500' : 'border-gray-300'}
697:   aria-invalid={hasError}
698:   aria-describedby={hasError ? 'error-message' : undefined}
699: />
700: {hasError && (
701:   <span id="error-message" className="text-red-500">
702:     <ErrorIcon aria-hidden="true" /> This field is required
703:   </span>
704: )}
705: ```
706: 
707: ## Mobile Accessibility
708: 
709: ### Touch Targets
710: 
711: Ensure touch targets are large enough:
712: 
713: ```css
714: /* Minimum 44x44px for iOS, 48x48dp for Android */
715: .button {
716:   min-height: 44px;
717:   min-width: 44px;
718:   padding: 12px 16px;
719: }
720: 
721: /* Add invisible touch area for small icons */
722: .icon-button {
723:   position: relative;
724:   padding: 8px;
725: }
726: 
727: .icon-button::before {
728:   content: "";
729:   position: absolute;
730:   top: -8px;
731:   right: -8px;
732:   bottom: -8px;
733:   left: -8px;
734: }
735: ```
736: 
737: ### Viewport and Zoom
738: 
739: Allow users to zoom:
740: 
741: ```html
742: <!-- ✅ Allows zooming -->
743: <meta name="viewport" content="width=device-width, initial-scale=1" />
744: 
745: <!-- ❌ Prevents zooming -->
746: <meta
747:   name="viewport"
748:   content="width=device-width, initial-scale=1, maximum-scale=1, user-scalable=no"
749: />
750: ```
751: 
752: ## Common Pitfalls
753: 
754: ### Placeholder Text as Labels
755: 
756: Don't use placeholders as the only label:
757: 
758: ```tsx
759: // ❌ Placeholder disappears when typing
760: <input placeholder="Email address" />
761: 
762: // ✅ Persistent label
763: <label>
764:   Email address
765:   <input type="email" />
766: </label>
767: 
768: // ✅ Floating label pattern
769: <div className="form-field">
770:   <input id="email" placeholder=" " />
771:   <label htmlFor="email">Email address</label>
772: </div>
773: ```
774: 
775: ### Empty Buttons
776: 
777: Always provide accessible text for icon buttons:
778: 
779: ```tsx
780: // ❌ No accessible name
781: <button onClick={handleDelete}>
782:   <TrashIcon />
783: </button>
784: 
785: // ✅ Screen reader text
786: <button onClick={handleDelete} aria-label="Delete item">
787:   <TrashIcon aria-hidden="true" />
788: </button>
789: 
790: // ✅ Visually hidden text
791: <button onClick={handleDelete}>
792:   <TrashIcon aria-hidden="true" />
793:   <span className="sr-only">Delete item</span>
794: </button>
795: ```
796: 
797: ### Disabled Form Elements
798: 
799: Disabled elements aren't focusable, which can confuse users:
800: 
801: ```tsx
802: // ❌ User can't understand why button is disabled
803: <button disabled={!isValid}>
804:   Submit
805: </button>
806: 
807: // ✅ Use aria-disabled and explain
808: <button
809:   aria-disabled={!isValid}
810:   aria-describedby="submit-help"
811:   onClick={isValid ? handleSubmit : undefined}
812:   className={!isValid ? 'opacity-50 cursor-not-allowed' : ''}
813: >
814:   Submit
815: </button>
816: <span id="submit-help">
817:   {!isValid && 'Please fill in all required fields'}
818: </span>
819: ```
````

## File: components/guides/building-components/references/as-child.mdx
````markdown
  1: ---
  2: title: asChild
  3: description: How to use the `asChild` prop to render a custom element within the component.
  4: type: reference
  5: summary: Using the asChild prop to replace default markup with custom elements while preserving component functionality and event handlers.
  6: prerequisites:
  7:   - /composition
  8:   - /types
  9: related:
 10:   - /polymorphism
 11:   - /state
 12: ---
 13: 
 14: The `asChild` prop is a powerful pattern in modern React component libraries. Popularized by [Radix UI](https://www.radix-ui.com/primitives/docs/guides/composition) and adopted by [shadcn/ui](https://ui.shadcn.com), this pattern allows you to replace default markup with custom elements while maintaining the component's functionality.
 15: 
 16: ## Understanding `asChild`
 17: 
 18: At its core, `asChild` changes how a component renders. When set to `true`, instead of rendering its default DOM element, the component merges its props, behaviors, and event handlers with its immediate child element.
 19: 
 20: ### Without `asChild`
 21: 
 22: ```tsx
 23: <Dialog.Trigger>
 24:   <button>Open Dialog</button>
 25: </Dialog.Trigger>
 26: ```
 27: 
 28: This renders nested elements:
 29: 
 30: ```html
 31: <button data-state="closed">
 32:   <button>Open Dialog</button>
 33: </button>
 34: ```
 35: 
 36: ### With `asChild`
 37: 
 38: ```tsx
 39: <Dialog.Trigger asChild>
 40:   <button>Open Dialog</button>
 41: </Dialog.Trigger>
 42: ```
 43: 
 44: This renders a single, merged element:
 45: 
 46: ```html
 47: <button data-state="closed">Open Dialog</button>
 48: ```
 49: 
 50: The Dialog.Trigger's functionality is composed onto your button, eliminating unnecessary wrapper elements.
 51: 
 52: ## How It Works
 53: 
 54: Under the hood, `asChild` uses React's composition capabilities to merge components:
 55: 
 56: ```tsx
 57: // Simplified implementation
 58: function Component({ asChild, children, ...props }) {
 59:   if (asChild) {
 60:     // Clone child and merge props
 61:     return React.cloneElement(children, {
 62:       ...props,
 63:       ...children.props,
 64:       // Merge event handlers
 65:       onClick: (e) => {
 66:         props.onClick?.(e);
 67:         children.props.onClick?.(e);
 68:       },
 69:     });
 70:   }
 71: 
 72:   // Render default element
 73:   return <button {...props}>{children}</button>;
 74: }
 75: ```
 76: 
 77: The component:
 78: 
 79: 1. Checks if `asChild` is true
 80: 2. Clones the child element
 81: 3. Merges props from both parent and child
 82: 4. Combines event handlers
 83: 5. Returns the enhanced child
 84: 
 85: ## Key Benefits
 86: 
 87: ### 1. Semantic HTML
 88: 
 89: `asChild` lets you use the most appropriate HTML element for your use case:
 90: 
 91: ```tsx
 92: // Use a link for navigation
 93: <AlertDialog.Trigger asChild>
 94:   <a href="/delete">Delete Account</a>
 95: </AlertDialog.Trigger>
 96: 
 97: // Use a custom button component
 98: <Tooltip.Trigger asChild>
 99:   <IconButton icon={<InfoIcon />} />
100: </Tooltip.Trigger>
101: ```
102: 
103: ### 2. Clean DOM Structure
104: 
105: Traditional composition often creates deeply nested DOM structures. `asChild` eliminates this "wrapper hell":
106: 
107: ```tsx
108: // Without asChild: Nested wrappers
109: <TooltipProvider>
110:   <Tooltip>
111:     <TooltipTrigger>
112:       <button>
113:         <span>Hover me</span>
114:       </button>
115:     </TooltipTrigger>
116:   </Tooltip>
117: </TooltipProvider>
118: 
119: // With asChild: Clean structure
120: <TooltipProvider>
121:   <Tooltip>
122:     <TooltipTrigger asChild>
123:       <button>Hover me</button>
124:     </TooltipTrigger>
125:   </Tooltip>
126: </TooltipProvider>
127: ```
128: 
129: ### 3. Design System Integration
130: 
131: `asChild` enables seamless integration with your existing design system components:
132: 
133: ```tsx
134: import { Button } from "@/components/ui/button";
135: 
136: <DropdownMenu.Trigger asChild>
137:   <Button variant="outline" size="icon">
138:     <MoreVertical className="h-4 w-4" />
139:   </Button>
140: </DropdownMenu.Trigger>;
141: ```
142: 
143: Your Button component receives all the necessary dropdown trigger behavior without modification.
144: 
145: ### 4. Component Composition
146: 
147: You can compose multiple behaviors onto a single element:
148: 
149: ```tsx
150: <Dialog.Trigger asChild>
151:   <Tooltip.Trigger asChild>
152:     <button>Open dialog (with tooltip)</button>
153:   </Tooltip.Trigger>
154: </Dialog.Trigger>
155: ```
156: 
157: This creates a button that both opens a dialog and shows a tooltip on hover.
158: 
159: ## Common Use Cases
160: 
161: ### Custom Trigger Elements
162: 
163: Replace default triggers with custom components:
164: 
165: ```tsx
166: // Custom link trigger
167: <Collapsible.Trigger asChild>
168:   <a href="#" className="text-blue-600 underline">
169:     Toggle Details
170:   </a>
171: </Collapsible.Trigger>
172: 
173: // Icon-only trigger
174: <Popover.Trigger asChild>
175:   <IconButton>
176:     <Settings className="h-4 w-4" />
177:   </IconButton>
178: </Popover.Trigger>
179: ```
180: 
181: ### Accessible Navigation
182: 
183: Maintain proper semantics for navigation elements:
184: 
185: ```tsx
186: <NavigationMenu.Link asChild>
187:   <Link href="/products" className="nav-link">
188:     Products
189:   </Link>
190: </NavigationMenu.Link>
191: ```
192: 
193: ### Form Integration
194: 
195: Integrate with form libraries while preserving functionality:
196: 
197: ```tsx
198: <FormField
199:   control={form.control}
200:   name="acceptTerms"
201:   render={({ field }) => (
202:     <FormItem>
203:       <Checkbox.Root asChild>
204:         <input type="checkbox" {...field} className="sr-only" />
205:       </Checkbox.Root>
206:     </FormItem>
207:   )}
208: />
209: ```
210: 
211: ## Best Practices
212: 
213: ### 1. Maintain Accessibility
214: 
215: When changing element types, ensure accessibility is preserved:
216: 
217: ```tsx
218: // ✅ Good - maintains button semantics
219: <Dialog.Trigger asChild>
220:   <button type="button">Open</button>
221: </Dialog.Trigger>
222: 
223: // ⚠️ Caution - ensure proper ARIA attributes
224: <Dialog.Trigger asChild>
225:   <div role="button" tabIndex={0}>Open</div>
226: </Dialog.Trigger>
227: ```
228: 
229: ### 2. Document Component Requirements
230: 
231: Clearly document when components support `asChild`:
232: 
233: ```tsx
234: interface TriggerProps {
235:   /**
236:    * Change the default rendered element for the one passed as a child,
237:    * merging their props and behavior.
238:    *
239:    * @default false
240:    */
241:   asChild?: boolean;
242:   children: React.ReactNode;
243: }
244: ```
245: 
246: ### 3. Test Child Components
247: 
248: Verify that custom components work correctly with `asChild`:
249: 
250: ```tsx
251: // Test that props are properly forwarded
252: const TestButton = (props) => {
253:   console.log("Received props:", props);
254:   return <button {...props} />;
255: };
256: 
257: <Tooltip.Trigger asChild>
258:   <TestButton>Test</TestButton>
259: </Tooltip.Trigger>;
260: ```
261: 
262: ### 4. Handle Edge Cases
263: 
264: Consider edge cases like conditional rendering:
265: 
266: ```tsx
267: // Handle conditional children
268: <Dialog.Trigger asChild>
269:   {isLoading ? (
270:     <Skeleton className="h-10 w-20" />
271:   ) : (
272:     <Button>Open Dialog</Button>
273:   )}
274: </Dialog.Trigger>
275: ```
276: 
277: ## Common Pitfalls
278: 
279: ### Not Spreading Props
280: 
281: As discussed in [Types](types.mdx), you should always spread props to the underlying element.
282: 
283: ```tsx
284: // ❌ Won't receive trigger behavior
285: const BadButton = ({ children }) => <button>{children}</button>;
286: 
287: // ✅ Properly receives all props
288: const GoodButton = ({ children, ...props }) => (
289:   <button {...props}>{children}</button>
290: );
291: ```
292: 
293: ### Multiple Children
294: 
295: Don't pass multiple children to a component that supports `asChild`. This will cause an error as the component will not know which child to use.
296: 
297: ```tsx
298: // ❌ Error - asChild expects single child
299: <Trigger asChild>
300:   <button>One</button>
301:   <button>Two</button>
302: </Trigger>
303: 
304: // ✅ Single child element
305: <Trigger asChild>
306:   <button>Single Button</button>
307: </Trigger>
308: ```
309: 
310: ### Fragment Children
311: 
312: Don't pass a fragment to a component that supports `asChild`. This will cause an error as fragments are not valid elements.
313: 
314: ```tsx
315: // ❌ Fragment is not a valid element
316: <Trigger asChild>
317:   <>Button</>
318: </Trigger>
319: 
320: // ✅ Actual element
321: <Trigger asChild>
322:   <button>Button</button>
323: </Trigger>
324: ```
````

## File: components/guides/building-components/references/composition.mdx
````markdown
  1: ---
  2: title: Composition
  3: description: The foundation of building modern UI components.
  4: type: conceptual
  5: summary: How to break monolithic components into smaller, focused subcomponents using the compound component pattern and naming conventions.
  6: prerequisites:
  7:   - /definitions
  8: related:
  9:   - /types
 10:   - /state
 11:   - /as-child
 12:   - /polymorphism
 13: ---
 14: 
 15: Composition, or composability, is the foundation of building modern UI components. It is one of the most powerful techniques for creating flexible, reusable components that can handle complex requirements without sacrificing API clarity.
 16: 
 17: Instead of cramming all functionality into a single component with dozens of props, composition distributes responsibility across multiple cooperating components.
 18: 
 19: Fernando gave a great talk about this at React Universe Conf 2025, where he shared his approach to rebuilding Slack's Message Composer as a composable component.
 20: 
 21: 
 22: ## Making a component composable
 23: 
 24: To make a component composable, you need to break it down into smaller, more focused components. For example, let's take this Accordion component:
 25: 
 26: ```tsx title="accordion.tsx"
 27: import { Accordion } from "@/components/ui/accordion";
 28: 
 29: const data = [
 30:   {
 31:     title: "Accordion 1",
 32:     content: "Accordion 1 content",
 33:   },
 34:   {
 35:     title: "Accordion 2",
 36:     content: "Accordion 2 content",
 37:   },
 38:   {
 39:     title: "Accordion 3",
 40:     content: "Accordion 3 content",
 41:   },
 42: ];
 43: 
 44: return <Accordion data={data} />;
 45: ```
 46: 
 47: While this Accordion component might seem simple, it's handling too many responsibilities. It's responsible for rendering the container, trigger and content; as well as handling the accordion state and data.
 48: 
 49: Customizing the styling of this component is difficult because it's tightly coupled. It likely requires global CSS overrides. Additionally, adding new functionality or tweaking the behavior requires modifying the component source code.
 50: 
 51: To solve this, we can break this down into smaller, more focused components.
 52: 
 53: ### 1. Root Component
 54: 
 55: First, let's focus on the container - the component that holds everything together i.e. the trigger and content. This container doesn't need to know about the data, but it does need to keep track of the open state.
 56: 
 57: However, we also want this state to be accessible by child components. So, let's use the Context API to create a context for the open state.
 58: 
 59: Finally, to allow for modification of the `div` element, we'll extend the default HTML attributes.
 60: 
 61: We'll call this component the "Root" component.
 62: 
 63: ```tsx title="@/components/ui/accordion.tsx"
 64: type AccordionProps = React.ComponentProps<"div"> & {
 65:   open: boolean;
 66:   setOpen: (open: boolean) => void;
 67: };
 68: 
 69: const AccordionContext = createContext<AccordionProps>({
 70:   open: false,
 71:   setOpen: () => {},
 72: });
 73: 
 74: export type AccordionRootProps = React.ComponentProps<"div"> & {
 75:   open: boolean;
 76:   setOpen: (open: boolean) => void;
 77: };
 78: 
 79: export const Root = ({
 80:   children,
 81:   open,
 82:   setOpen,
 83:   ...props
 84: }: AccordionRootProps) => (
 85:   <AccordionContext.Provider value={{ open, setOpen }}>
 86:     <div {...props}>{children}</div>
 87:   </AccordionContext.Provider>
 88: );
 89: ```
 90: 
 91: ### 2. Item Component
 92: 
 93: The Item component is the element that contains the accordion item. It is simply a wrapper for each item in the accordion.
 94: 
 95: ```tsx title="@/components/ui/accordion.tsx"
 96: export type AccordionItemProps = React.ComponentProps<"div">;
 97: 
 98: export const Item = (props: AccordionItemProps) => <div {...props} />;
 99: ```
100: 
101: ### 3. Trigger Component
102: 
103: The Trigger component is the element that opens the accordion when activated. It is responsible for:
104: 
105: - Rendering as a button by default (can be customized with `asChild`)
106: - Handling click events to open the accordion
107: - Managing focus when accordion closes
108: - Providing proper ARIA attributes
109: 
110: Let's add this component to our Accordion component.
111: 
112: ```tsx title="@/components/ui/accordion.tsx"
113: export type AccordionTriggerProps = React.ComponentProps<"button"> & {
114:   asChild?: boolean;
115: };
116: 
117: export const Trigger = ({ asChild, ...props }: AccordionTriggerProps) => (
118:   <AccordionContext.Consumer>
119:     {({ open, setOpen }) => (
120:       <button onClick={() => setOpen(!open)} {...props} />
121:     )}
122:   </AccordionContext.Consumer>
123: );
124: ```
125: 
126: ### 4. Content Component
127: 
128: The Content component is the element that contains the accordion content. It is responsible for:
129: 
130: - Rendering the content when the accordion is open
131: - Providing proper ARIA attributes
132: 
133: Let's add this component to our Accordion component.
134: 
135: ```tsx title="@/components/ui/accordion.tsx"
136: export type AccordionContentProps = React.ComponentProps<"div"> & {
137:   asChild?: boolean;
138: };
139: 
140: export const Content = ({ asChild, ...props }: AccordionContentProps) => (
141:   <AccordionContext.Consumer>
142:     {({ open }) => <div {...props} />}
143:   </AccordionContext.Consumer>
144: );
145: ```
146: 
147: ### 5. Putting it all together
148: 
149: Now that we have all the components, we can put them together in our original file.
150: 
151: ```tsx title="accordion.tsx"
152: import * as Accordion from "@/components/ui/accordion";
153: 
154: const data = [
155:   {
156:     title: "Accordion 1",
157:     content: "Accordion 1 content",
158:   },
159:   {
160:     title: "Accordion 2",
161:     content: "Accordion 2 content",
162:   },
163:   {
164:     title: "Accordion 3",
165:     content: "Accordion 3 content",
166:   },
167: ];
168: 
169: return (
170:   <Accordion.Root open={false} setOpen={() => {}}>
171:     {data.map((item) => (
172:       <Accordion.Item key={item.title}>
173:         <Accordion.Trigger>{item.title}</Accordion.Trigger>
174:         <Accordion.Content>{item.content}</Accordion.Content>
175:       </Accordion.Item>
176:     ))}
177:   </Accordion.Root>
178: );
179: ```
180: 
181: ## Naming Conventions
182: 
183: When building composable components, consistent naming conventions are crucial for creating intuitive and predictable APIs. Both shadcn/ui and Radix UI follow established patterns that have become the de facto standard in the React ecosystem.
184: 
185: ### Root Components
186: 
187: The `Root` component serves as the main container that wraps all other sub-components. It typically manages shared state and context by providing a context to all child components.
188: 
189: ```tsx
190: <AccordionRoot>{/* Child components */}</AccordionRoot>
191: ```
192: 
193: ### Interactive Elements
194: 
195: Interactive components that trigger actions or toggle states use descriptive names:
196: 
197: - `Trigger` - The element that initiates an action (opening, closing, toggling)
198: - `Content` - The element that contains the main content being shown/hidden
199: 
200: ```tsx
201: <CollapsibleTrigger>Click to expand</CollapsibleTrigger>
202: <CollapsibleContent>
203:   Hidden content revealed here
204: </CollapsibleContent>
205: ```
206: 
207: ### Content Structure
208: 
209: For components with structured content areas, use semantic names that describe their purpose:
210: 
211: - `Header` - Top section containing titles or controls
212: - `Body` - Main content area
213: - `Footer` - Bottom section for actions or metadata
214: 
215: ```tsx
216: <DialogHeader>
217:   {/* Dialog title */}
218: </DialogHeader>
219: <DialogBody>
220:   {/* Dialog content */}
221: </DialogBody>
222: <DialogFooter>
223:   {/* Dialog footer */}
224: </DialogFooter>
225: ```
226: 
227: ### Informational Components
228: 
229: Components that provide information or context use descriptive suffixes:
230: 
231: - `Title` - Primary heading or label
232: - `Description` - Supporting text or explanatory content
233: 
234: ```tsx
235: <CardTitle>Project Statistics</CardTitle>
236: <CardDescription>
237:   View your project's performance over time
238: </CardDescription>
239: ```
````

## File: components/guides/building-components/references/data-attributes.mdx
````markdown
  1: ---
  2: title: Data Attributes
  3: description: Using data attributes for declarative styling and component identification.
  4: type: reference
  5: summary: Using data-state for declarative visual state styling and data-slot for stable component identification in Tailwind-based systems.
  6: prerequisites:
  7:   - /composition
  8:   - /styling
  9: related:
 10:   - /design-tokens
 11:   - /accessibility
 12: ---
 13: 
 14: Data attributes provide a powerful way to expose component state and structure to consumers, enabling flexible styling without prop explosion. Modern component libraries use two primary patterns: `data-state` for visual states and `data-slot` for component identification.
 15: 
 16: ## Styling state with data-state
 17: 
 18: One of the most common anti-patterns in component styling is exposing separate className props for different states.
 19: 
 20: In less modern components, you'll often see APIs like this:
 21: 
 22: ```tsx
 23: <Dialog
 24:   openClassName="bg-black"
 25:   closedClassName="bg-white"
 26:   classes={{
 27:     open: "opacity-100",
 28:     closed: "opacity-0",
 29:   }}
 30: />
 31: ```
 32: 
 33: This approach has several problems:
 34: 
 35: - It couples the component's internal state to its styling API
 36: - It creates an explosion of props as components grow more complex
 37: - It makes the component harder to use and maintain
 38: - It prevents styling based on state combinations
 39: 
 40: ### The solution: data-state attributes
 41: 
 42: Instead, use `data-*` attributes to expose component state declaratively. This allows consumers to style components based on state using standard CSS selectors:
 43: 
 44: ```tsx title="component.tsx"
 45: const Dialog = ({ className, ...props }: DialogProps) => {
 46:   const [isOpen, setIsOpen] = useState(false);
 47: 
 48:   return (
 49:     <div
 50:       data-state={isOpen ? "open" : "closed"}
 51:       className={cn("transition-all", className)}
 52:       {...props}
 53:     />
 54:   );
 55: };
 56: ```
 57: 
 58: Now consumers can style the component based on state from the outside:
 59: 
 60: ```tsx title="app.tsx"
 61: <Dialog className="data-[state=open]:opacity-100 data-[state=closed]:opacity-0" />
 62: ```
 63: 
 64: ### Benefits of this approach
 65: 
 66: 1. **Single className prop** - No need for multiple state-specific className props
 67: 2. **Composable** - Combine multiple data attributes for complex states
 68: 3. **Standard CSS** - Works with any CSS-in-JS solution or plain CSS
 69: 4. **Type-safe** - TypeScript can infer data attribute values
 70: 5. **Inspectable** - States are visible in DevTools as HTML attributes
 71: 
 72: ### Common state patterns
 73: 
 74: Use data attributes for all kinds of component state:
 75: 
 76: ```tsx
 77: // Open/closed state
 78: <Accordion data-state={isOpen ? 'open' : 'closed'} />
 79: 
 80: // Selected state
 81: <Tab data-state={isSelected ? 'active' : 'inactive'} />
 82: 
 83: // Disabled state (in addition to disabled attribute)
 84: <Button data-disabled={isDisabled} disabled={isDisabled} />
 85: 
 86: // Loading state
 87: <Button data-loading={isLoading} />
 88: 
 89: // Orientation
 90: <Slider data-orientation="horizontal" />
 91: 
 92: // Side/position
 93: <Tooltip data-side="top" />
 94: ```
 95: 
 96: ### Styling with Tailwind
 97: 
 98: Tailwind supports arbitrary variants, making data attribute styling elegant:
 99: 
100: ```tsx
101: <Dialog
102:   className={cn(
103:     // Base styles
104:     "rounded-lg border p-4",
105:     // State-based styles
106:     "data-[state=open]:animate-in data-[state=open]:fade-in",
107:     "data-[state=closed]:animate-out data-[state=closed]:fade-out",
108:     // Multiple attributes
109:     "data-[state=open][data-side=top]:slide-in-from-top-2",
110:   )}
111: />
112: ```
113: 
114: For commonly-used states, you can extend Tailwind's configuration:
115: 
116: ```js title="tailwind.config.js"
117: module.exports = {
118:   theme: {
119:     extend: {
120:       data: {
121:         open: 'state="open"',
122:         closed: 'state="closed"',
123:         active: 'state="active"',
124:       },
125:     },
126:   },
127: };
128: ```
129: 
130: Now you can use shorthand:
131: 
132: ```tsx
133: <Dialog className="data-open:opacity-100 data-closed:opacity-0" />
134: ```
135: 
136: ### Integration with Radix UI
137: 
138: This pattern is used extensively by [Radix UI](https://www.radix-ui.com/), which automatically applies data attributes to its primitives:
139: 
140: ```tsx
141: import * as Dialog from "@radix-ui/react-dialog";
142: 
143: <Dialog.Root>
144:   <Dialog.Trigger />
145:   <Dialog.Portal>
146:     {/* Radix automatically adds data-state="open" | "closed" */}
147:     <Dialog.Overlay className="data-[state=open]:animate-in data-[state=closed]:animate-out" />
148:     <Dialog.Content className="data-[state=open]:fade-in data-[state=closed]:fade-out" />
149:   </Dialog.Portal>
150: </Dialog.Root>;
151: ```
152: 
153: Other data attributes Radix provides include:
154: 
155: - `data-state` - open/closed, active/inactive, on/off
156: - `data-side` - top/right/bottom/left (for positioned elements)
157: - `data-align` - start/center/end (for positioned elements)
158: - `data-orientation` - horizontal/vertical
159: - `data-disabled` - present when disabled
160: - `data-placeholder` - present when showing placeholder
161: 
162: ## Component identification with data-slot
163: 
164: While `data-state` tracks visual states, `data-slot` identifies component types within a composition. This pattern, popularized by [shadcn/ui](https://ui.shadcn.com/), allows parent components to target and style specific child components without relying on fragile class names or element selectors.
165: 
166: ### The problem with child targeting
167: 
168: Traditional approaches to styling child components have significant limitations:
169: 
170: ```tsx
171: // Relies on element types - breaks if implementation changes
172: <form className="[&_input]:rounded-lg [&_button]:mt-4" />
173: 
174: // Relies on class names - breaks if classes change
175: <form className="[&_.text-input]:rounded-lg" />
176: 
177: // Requires passing classes through props - verbose
178: <form>
179:   <input className={inputClasses} />
180:   <button className={buttonClasses} />
181: </form>
182: ```
183: 
184: ### The solution: data-slot attributes
185: 
186: Use `data-slot` to give components stable identifiers that can be targeted by parents:
187: 
188: ```tsx title="field-set.tsx"
189: function FieldSet({ className, ...props }: React.ComponentProps<"fieldset">) {
190:   return (
191:     <fieldset
192:       data-slot="field-set"
193:       className={cn(
194:         "flex flex-col gap-6",
195:         // Target specific child slots
196:         "has-[>[data-slot=checkbox-group]]:gap-3",
197:         "has-[>[data-slot=radio-group]]:gap-3",
198:         className,
199:       )}
200:       {...props}
201:     />
202:   );
203: }
204: ```
205: 
206: ```tsx title="checkbox-group.tsx"
207: function CheckboxGroup({ className, ...props }: React.ComponentProps<"div">) {
208:   return (
209:     <div
210:       data-slot="checkbox-group"
211:       className={cn("flex flex-col gap-2", className)}
212:       {...props}
213:     />
214:   );
215: }
216: ```
217: 
218: ### Benefits of data-slot
219: 
220: 1. **Stable identifiers** - Won't break when implementation details change
221: 2. **Semantic targeting** - Target based on component purpose, not structure
222: 3. **Encapsulation** - Internal classes remain private
223: 4. **Composable** - Works with arbitrary nesting and composition
224: 5. **Type-safe** - Can be validated and documented
225: 
226: ### Using `has-[]` for parent-aware styling
227: 
228: Tailwind's `has-[]` selector combined with `data-slot` creates powerful parent-aware styling:
229: 
230: ```tsx title="form.tsx"
231: function Form({ className, ...props }: React.ComponentProps<"form">) {
232:   return (
233:     <form
234:       data-slot="form"
235:       className={cn(
236:         "space-y-4",
237:         // Adjust spacing when specific slots are present
238:         "has-[>[data-slot=form-section]]:space-y-6",
239:         "has-[>[data-slot=inline-fields]]:space-y-2",
240:         // Style based on slot states
241:         "has-[[data-slot=submit-button][data-loading=true]]:opacity-50",
242:         className,
243:       )}
244:       {...props}
245:     />
246:   );
247: }
248: ```
249: 
250: ### Using `[&_]` for descendant targeting
251: 
252: For deeper nesting, use the `[&_selector]` pattern to target any descendant:
253: 
254: ```tsx title="card.tsx"
255: function Card({ className, ...props }: React.ComponentProps<"div">) {
256:   return (
257:     <div
258:       data-slot="card"
259:       className={cn(
260:         "rounded-lg border p-4",
261:         // Target any descendant with data-slot
262:         "[&_[data-slot=card-header]]:mb-4",
263:         "[&_[data-slot=card-title]]:text-lg [&_[data-slot=card-title]]:font-semibold",
264:         "[&_[data-slot=card-description]]:text-sm [&_[data-slot=card-description]]:text-muted-foreground",
265:         "[&_[data-slot=card-footer]]:mt-4 [&_[data-slot=card-footer]]:border-t [&_[data-slot=card-footer]]:pt-4",
266:         className,
267:       )}
268:       {...props}
269:     />
270:   );
271: }
272: ```
273: 
274: ### Global CSS with data-slot
275: 
276: Data slots work beautifully with global CSS for theme-wide consistency:
277: 
278: ```css title="globals.css"
279: /* Style all buttons within forms */
280: [data-slot="form"] [data-slot="button"] {
281:   @apply w-full sm:w-auto;
282: }
283: 
284: /* Style submit buttons specifically */
285: [data-slot="form"] [data-slot="submit-button"] {
286:   @apply bg-primary text-primary-foreground;
287: }
288: 
289: /* Adjust inputs within inline layouts */
290: [data-slot="inline-fields"] [data-slot="input"] {
291:   @apply flex-1;
292: }
293: 
294: /* Style based on state combinations */
295: [data-slot="dialog"][data-state="open"] [data-slot="dialog-content"] {
296:   @apply animate-in fade-in;
297: }
298: ```
299: 
300: ### Naming conventions
301: 
302: Follow these conventions for consistent `data-slot` naming:
303: 
304: 1. **Use kebab-case** - `data-slot="form-field"` not `data-slot="formField"`
305: 2. **Be specific** - `data-slot="submit-button"` not `data-slot="button"`
306: 3. **Match component purpose** - Name reflects what it does, not how it looks
307: 4. **Avoid implementation details** - `data-slot="user-avatar"` not `data-slot="rounded-image"`
308: 
309: ```tsx
310: // Good examples
311: data-slot="search-input"
312: data-slot="navigation-menu"
313: data-slot="error-message"
314: data-slot="submit-button"
315: data-slot="card-header"
316: 
317: // Avoid
318: data-slot="input"           // Too generic
319: data-slot="blueButton"      // Includes styling
320: data-slot="div-wrapper"     // Implementation detail
321: data-slot="mainContent"     // Use camelCase
322: ```
323: 
324: ## When to use data attributes vs props
325: 
326: Understanding when to use each pattern is key to a clean API:
327: 
328: ### `data-state` use cases
329: 
330: - **Visual states** - open/closed, active/inactive, loading, etc.
331: - **Layout states** - orientation, side, alignment
332: - **Interaction states** - hover, focus, disabled (when you need to style children)
333: 
334: ### `data-slot` use cases
335: 
336: - **Component identification** - Stable identifiers for targeting
337: - **Composition patterns** - Parent-child relationships
338: - **Global styling** - Theme-wide component styling
339: - **Variant-independent targeting** - Target any variant of a component
340: 
341: ### `props` use cases
342: 
343: - **Variants** - Different visual designs (primary, secondary, destructive)
344: - **Sizes** - sm, md, lg
345: - **Behavioral configuration** - controlled/uncontrolled, default values
346: - **Event handlers** - onClick, onChange, etc.
347: 
348: ### Combined approach
349: 
350: A well-designed component uses all three patterns appropriately:
351: 
352: ```tsx title="button.tsx"
353: type ButtonProps = {
354:   variant?: "primary" | "secondary" | "destructive";
355:   size?: "sm" | "md" | "lg";
356:   loading?: boolean;
357:   disabled?: boolean;
358:   onClick?: () => void;
359:   className?: string;
360: };
361: 
362: const Button = ({
363:   variant = "primary",
364:   size = "md",
365:   loading,
366:   disabled,
367:   className,
368:   ...props
369: }: ButtonProps) => {
370:   return (
371:     <button
372:       // Slot for targeting
373:       data-slot="button"
374:       // State for conditional styling
375:       data-loading={loading}
376:       data-disabled={disabled}
377:       className={cn(
378:         // Variant styles via props
379:         buttonVariants({ variant, size }),
380:         // Additional state styling allowed via className
381:         className,
382:       )}
383:       disabled={disabled}
384:       {...props}
385:     />
386:   );
387: };
388: ```
389: 
390: Now the button can be used and styled in multiple ways:
391: 
392: ```tsx
393: // Basic usage with variants
394: <Button variant="primary" size="lg">Submit</Button>
395: 
396: // Parent targeting via data-slot
397: <form className="[&_[data-slot=button]]:w-full">
398:   <Button>Submit</Button>
399: </form>
400: 
401: // State-based styling via data-state
402: <Button
403:   loading={isLoading}
404:   className="data-[loading=true]:opacity-50"
405: >
406:   Submit
407: </Button>
408: 
409: // Global CSS can target any button
410: // [data-slot="button"][data-loading="true"] { ... }
411: ```
412: 
413: Data attributes provide a robust foundation for styling modern component libraries. By using `data-state` for visual states and `data-slot` for component identification, you create a flexible, maintainable API that scales from simple components to complex design systems.
````

## File: components/guides/building-components/references/definitions.mdx
````markdown
  1: ---
  2: title: Definitions
  3: description: This page establishes precise terminology used throughout the specification. Terms are intentionally framework agnostic, but we will use React for examples.
  4: type: reference
  5: summary: Precise terminology for the specification covering primitives, components, patterns, blocks, pages, templates, and utilities.
  6: related:
  7:   - /principles
  8:   - /composition
  9: ---
 10: 
 11: ## 1. Artifact Taxonomy
 12: 
 13: ### 1.1 Primitive
 14: 
 15: A primitive (or, unstyled component) is the **lowest‑level building block** that provides behavior and accessibility without any styling.
 16: 
 17: Primitives are completely headless (i.e. unstyled) and encapsulate semantics, focus management, keyboard interaction, layering/portals, ARIA wiring, measurement, and similar concerns. They provide the behavioral foundation but require styling to become finished UI.
 18: 
 19: Examples:
 20: 
 21: - [Radix UI Primitives](https://www.radix-ui.com/primitives) (Dialog, Popover, Tooltip, etc.)
 22: - [React Aria Components](https://react-spectrum.adobe.com/react-aria)
 23: - [Base UI](https://base-ui.com)
 24: - [Headless UI](https://headlessui.com/)
 25: 
 26: Expectations:
 27: 
 28: - Completely unstyled (headless).
 29: - Single responsibility; composable into styled components.
 30: - Ships with exhaustive a11y behavior for its role.
 31: - Versioning favors stability; breaking changes are rare and documented.
 32: 
 33: <Callout>
 34:   The terms primitive and component are typically used interchangeably across
 35:   the web, but they are not the same.
 36: </Callout>
 37: 
 38: ### 1.2 Component
 39: 
 40: A component is a styled, reusable UI unit that adds visual design to primitives or composes multiple elements to create complete, functional interface elements.
 41: 
 42: Components are still relatively low-level but include styling, making them immediately usable in applications. They typically wrap unstyled primitives with default visual design while remaining customizable.
 43: 
 44: Examples:
 45: 
 46: - [shadcn/ui components](https://ui.shadcn.com/) (styled wrappers of Radix primitives)
 47: - [Material UI components](https://mui.com/components/)
 48: - [Ant Design components](https://ant.design/components/overview/)
 49: 
 50: Expectations:
 51: 
 52: - Clear props API; supports controlled and uncontrolled usage where applicable.
 53: - Includes default styling but remains override-friendly (classes, tokens, slots).
 54: - Fully keyboard accessible and screen-reader friendly (inherits from primitives).
 55: - Composable (children/slots, render props, or compound subcomponents).
 56: - May be built from primitives or implement behavior directly with styling.
 57: 
 58: ### 1.3 Pattern
 59: 
 60: Patterns are a specific composition of primitives or components that are used to solve a specific UI/UX problem.
 61: 
 62: Examples:
 63: 
 64: - Form validation with inline errors
 65: - Confirming destructive actions
 66: - Typeahead search
 67: - Optimistic UI
 68: 
 69: Expectations.
 70: 
 71: - Describes behavior, a11y, keyboard map, and failure modes.
 72: - May include reference implementations in multiple frameworks.
 73: 
 74: ### 1.4 Block
 75: 
 76: An opinionated, production-ready composition of components that solves a concrete interface use case (often product-specific) with content scaffolding. Blocks trade generality for speed of adoption.
 77: 
 78: Examples:
 79: 
 80: - Pricing table
 81: - Auth screens
 82: - Onboarding stepper
 83: - AI chat panel
 84: - Billing settings form
 85: 
 86: Expectations.
 87: 
 88: - Strong defaults, copy-paste friendly, easily branded/themed.
 89: - Minimal logic beyond layout and orchestration; domain logic is stubbed via handlers.
 90: - Accepts data via props; never hides data behind fetches without a documented adapter.
 91: 
 92: <AuthorNote
 93:   name="Rob Austin"
 94:   role="Founder of shadcnblocks.com"
 95:   githubUsername="JugglerX"
 96:   link="https://www.shadcnblocks.com/"
 97: >
 98:   Blocks are typically not reusable like a component. You don't import them, but
 99:   they typically import components and primitives. This makes them good
100:   candidates for a [Registry](registry.mdx) distribution method.
101: </AuthorNote>
102: 
103: ### 1.5 Page
104: 
105: A complete, single-route view composed of multiple blocks arranged to serve a specific user-facing purpose. Pages combine blocks into a cohesive layout that represents one destination in an application.
106: 
107: Examples:
108: 
109: - Landing page (hero block + features block + pricing block + footer block)
110: - Product detail page (image gallery block + product info block + reviews block)
111: - Dashboard page (stats block + chart block + activity feed block)
112: 
113: Expectations:
114: 
115: - Combines multiple blocks into a unified layout for a single route.
116: - Focuses on layout and block orchestration rather than component-level details.
117: - May include page-specific logic for data coordination between blocks.
118: - Self-contained for a single URL/route; not intended to be reused across routes.
119: 
120: ### 1.6 Template
121: 
122: A multi-page collection or full-site scaffold that bundles pages, routing configuration, shared layouts, global providers, and project structure. Templates are complete starting points for entire applications or major application sections.
123: 
124: Examples:
125: 
126: - [TailwindCSS Templates](https://tailwindui.com/templates)
127: - [shadcnblocks Templates](https://www.shadcnblocks.com/templates) (full application shells)
128: - "SaaS starter" (auth pages + dashboard pages + settings pages + marketing pages)
129: - "E-commerce template" (storefront + product pages + checkout flow + admin pages)
130: 
131: Expectations:
132: 
133: - Includes multiple pages with routing/navigation structure.
134: - Provides global configuration (theme providers, auth context, layout shells).
135: - Opinionated project structure with clear conventions.
136: - Designed as a comprehensive starting point; fork and customize rather than import as dependency.
137: - May include build configuration, deployment setup, and development tooling.
138: 
139: ### 1.7 Utility (Non-visual)
140: 
141: A helper exported for developer ergonomics or composition; not rendered UI.
142: 
143: Examples:
144: 
145: - React hooks (useControllableState, useId)
146: - Class utilities
147: - Keybinding helpers
148: - Focus scopes
149: 
150: Expectations.
151: 
152: - Side-effect free (except where explicitly documented).
153: - Testable in isolation; supports tree-shaking.
154: 
155: ## 2. API and Composition Vocabulary
156: 
157: ### 2.1 Props API
158: 
159: The public configuration surface of a component. Props are stable, typed, and documented with defaults and a11y ramifications.
160: 
161: ### 2.2 Children / Slots
162: 
163: Placeholders for caller-provided structure or content.
164: 
165: - Children (implicit slot). JSX between opening/closing tags.
166: - Named slots. Props like icon, footer, or `<Component.Slot>` subcomponents.
167: - Slot forwarding. Passing DOM attributes/className/refs through to the underlying element.
168: 
169: ### 2.3 Render Prop (Function-as-Child)
170: 
171: A function child used to delegate rendering while the parent supplies state/data.
172: 
173: ```tsx
174: <ParentComponent data={data}>
175:   {(item) => <ChildComponent key={item.id} {...item} />}
176: </ParentComponent>
177: ```
178: 
179: Use when the parent must own data/behavior but the consumer must fully control markup.
180: 
181: ### 2.4 Controlled vs. Uncontrolled
182: 
183: **Controlled** and **uncontrolled** are terms used to describe the state of a component.
184: 
185: **Controlled** components have their value driven by props, and typically emit an `onChange` event (source of truth is the parent). **Uncontrolled** components hold internal state; and may expose a `defaultValue` and imperative reset.
186: 
187: Many inputs should support both. Learn more about [controlled and uncontrolled state](state.mdx).
188: 
189: ### 2.5 Provider / Context
190: 
191: A top-level component that supplies shared state/configuration to a subtree (e.g., theme, locale, active tab id). Providers are explicitly documented with required placement.
192: 
193: ### 2.6 Portal
194: 
195: Rendering UI outside the DOM hierarchy to manage layering/stacking context (e.g., modals, popovers, toasts), while preserving a11y (focus trap, aria-modal, inert background).
196: 
197: ## 3. Styling and Theming Vocabulary
198: 
199: ### 3.1 Headless
200: 
201: Implements behavior and accessibility without prescribing appearance. Requires the consumer to supply styling.
202: 
203: ### 3.2 Styled
204: 
205: Ships with default visual design (CSS classes, inline styles, or tokens) but remains override-friendly (className merge, CSS vars, theming).
206: 
207: ### 3.3 Variants
208: 
209: Discrete, documented style or behavior permutations exposed via props (e.g., `size="sm|md|lg"`, `tone="neutral|destructive"`). Variants are not separate components.
210: 
211: ### 3.4 Design Tokens
212: 
213: Named, platform-agnostic values (e.g., `--color-bg`, `--radius-md`, `--space-2`) that parameterize visual design and support theming.
214: 
215: ## 4. Accessibility Vocabulary
216: 
217: ### 4.1 Role / State / Property
218: 
219: WAI-ARIA attributes that communicate semantics (`role="menu"`), state (`aria-checked`), and relationships (`aria-controls`, `aria-labelledby`).
220: 
221: ### 4.2 Keyboard Map
222: 
223: The documented set of keyboard interactions for a widget (e.g., `Tab`, `Arrow keys`, `Home/End`, `Escape`). Every interactive component declares and implements a keyboard map.
224: 
225: ### 4.3 Focus Management
226: 
227: Rules for initial focus, roving focus, focus trapping, and focus return on teardown.
228: 
229: ## 5. Distribution Vocabulary
230: 
231: ### 5.1 Package (Registry Distribution)
232: 
233: The component/library is published to a package registry (e.g., `npm`) and imported via a bundler. Favors versioned updates and dependency management.
234: 
235: ### 5.2 Copy-and-Paste (Source Distribution)
236: 
237: Source code is integrated directly into the consumer's repository (often via a CLI). Favors ownership, customization, and zero extraneous runtime.
238: 
239: ### 5.3 Registry (Catalog)
240: 
241: A curated index of artifacts (primitives, components, blocks, templates) with metadata, previews, and install/copy instructions. A registry is not necessarily a package manager.
242: 
243: ## 6. Classification Heuristics
244: 
245: Use this decision flow to name and place an artifact:
246: 
247: 1. Does it encapsulate a single behavior or a11y concern, with no styling? → **Primitive**
248: 2. Is it a styled, reusable UI element that adds visual design to primitives or composes multiple elements? → **Component**
249: 3. Does it solve a concrete product use case with opinionated composition and copy? → **Block**
250: 4. Does it scaffold a page/flow with routing/providers and replaceable regions? → **Template**
251: 5. Is it documentation of a recurring solution, independent of implementation? → **Pattern**
252: 6. Is it non-visual logic for ergonomics/composition? → **Utility**
253: 
254: ## 7. Non-Goals and Clarifications
255: 
256: - Web Components vs. "Components." In this spec, "component" refers to a reusable UI unit (examples in React). It does not imply the HTML Custom Elements standard unless explicitly stated. Equivalent principles apply across frameworks.
257: - Widgets. The term “widget” is avoided due to ambiguity; use component (general) or pattern (documentation-only solution).
258: - Themes vs. Styles. A theme is a parameterization of styles (via tokens). Styles are the concrete presentation. Components should support themes; blocks/templates may ship opinionated styles plus theming hooks.
````

## File: components/guides/building-components/references/design-tokens.mdx
````markdown
 1: ---
 2: title: Design Tokens
 3: description: How semantic naming conventions and design tokens create a flexible, maintainable theming system.
 4: type: conceptual
 5: summary: Semantic CSS variable architecture for theming with layers of abstraction that separate what something is from how it looks.
 6: prerequisites:
 7:   - /styling
 8: related:
 9:   - /data-attributes
10: ---
11: 
12: One of the core foundations of modern component libraries lies in their thoughtful approach to styling. Rather than hardcoding colors or creating rigid class systems, we can employ a semantic naming convention that separates the concerns of theme, context, and usage.
13: 
14: This semantic naming convention is known as design tokens. This architectural decision creates a maintainable, flexible system that scales beautifully across applications.
15: 
16: ## The Philosophy of Semantic CSS Variables
17: 
18: Traditional CSS approaches often couple color values directly to their usage contexts, creating brittle systems that are difficult to maintain. Design tokens take a different approach by creating layers of abstraction that separate what something is from how it looks.
19: 
20: ## Understanding the Variable Architecture
21: 
22: Let's examine how we can structure our CSS variables to create this flexible system:
23: 
24: ```css title="globals.css"
25: @import "tailwindcss";
26: @import "tw-animate-css";
27: 
28: @custom-variant dark (&:is(.dark *));
29: 
30: @theme inline {
31:   --color-background: var(--background);
32:   --color-foreground: var(--foreground);
33:   --color-primary: var(--primary);
34:   --color-primary-foreground: var(--primary-foreground);
35: }
36: 
37: :root {
38:   --background: oklch(1 0 0);
39:   --foreground: oklch(0.145 0 0);
40:   --primary: oklch(0.205 0 0);
41:   --primary-foreground: oklch(0.985 0 0);
42: }
43: 
44: .dark {
45:   --background: oklch(0.145 0 0);
46:   --foreground: oklch(0.985 0 0);
47:   --primary: oklch(0.922 0 0);
48:   --primary-foreground: oklch(0.205 0 0);
49: }
50: ```
51: 
52: In the above example, we have four design tokens:
53: 
54: - `--background`, which is used for background colors (primarily the background of the page)
55: - `--foreground`, which is used for foreground colors (the general text color)
56: - `--primary`, which is used for primary colors (the main color of the brand)
57: - `--primary-foreground`, which is used for primary foreground colors (the text color, as seen against the primary color)
````

## File: components/guides/building-components/references/docs.mdx
````markdown
  1: ---
  2: title: Docs
  3: description: How to document your components.
  4: type: guide
  5: summary: Essential documentation sections for components including demos, installation, API reference, accessibility notes, and changelog.
  6: prerequisites:
  7:   - /composition
  8: related:
  9:   - /registry
 10:   - /npm
 11:   - /marketplaces
 12: ---
 13: 
 14: Good documentation is essential for making your components accessible and easy to use. This guide outlines the key elements every component documentation page should include.
 15: 
 16: ## Documentation Framework
 17: 
 18: To scale your documentation, you can use a documentation framework. There are many options available depending on your projects' language and project needs. Popular options include:
 19: 
 20: - [Fumadocs](https://fumadocs.dev/) - Fast, feature-rich documentation framework for Next.js
 21: - [Nextra](https://nextra.site/) - Markdown-based documentation with built-in search and theming
 22: - [Content Collections](https://content-collections.dev/) - Type-safe content management for documentation
 23: - [Docusaurus](https://docusaurus.io/) - Feature-rich documentation sites with versioning support
 24: - [VitePress](https://vitepress.dev/) - Vue-powered static site generator optimized for documentation
 25: 
 26: Preferably, your framework choice should support syntax highlighting, custom components and be generally well designed.
 27: 
 28: ## Essential Documentation Sections
 29: 
 30: ### Overview
 31: 
 32: Start with a brief introduction explaining what the component does and when to use it.
 33: 
 34: ### Demo, Source Code, and Preview
 35: 
 36: For a great first impression for developers, you should include a demo that shows the component in action, as well as the code used to create the demo.
 37: 
 38: If you're using an open source [Registry](registry.mdx), you can also include a preview of the source code that is used to create the component.
 39: 
 40: Use code blocks with syntax highlighting and copy-to-clipboard functionality. Consider using tabbed interfaces to switch between these views without cluttering the page.
 41: 
 42: ### Installation
 43: 
 44: Include a clear instruction on how to install the component. Preferably this should be a single command you can copy and paste into your terminal.
 45: 
 46: If you're building on shadcn/ui, you can use the [shadcn CLI](https://ui.shadcn.com/docs/cli) to install the component e.g.
 47: 
 48: ```package-install
 49: npx shadcn@latest add <your-component-url>
 50: ```
 51: 
 52: If you're publishing to a [Marketplace](marketplaces.mdx), you can use the marketplace's CLI to install the component e.g.
 53: 
 54: ```package-install
 55: npx shadcn@latest add https://21st.dev/r/<your-author>/<your-component>
 56: ```
 57: 
 58: If you're not using shadcn/ui but you are building a [Registry](registry.mdx), you could build your own CLI to install the component, e.g.
 59: 
 60: ```package-install
 61: npx your-registry-cli@latest add <your-component-url>
 62: ```
 63: 
 64: Lastly, if you're publishing to npm, you can use the npm CLI to install the component e.g.
 65: 
 66: ```package-install
 67: npm install <your-component-name>
 68: ```
 69: 
 70: <Callout>
 71:   To show multiple installation options like we've done above, you can use
 72:   something like Fumadocs' [`package-install`
 73:   syntax](https://fumadocs.dev/docs/headless/mdx/install).
 74: </Callout>
 75: 
 76: ### Features
 77: 
 78: List the key features of your component to help users quickly understand its capabilities and advantages. For example:
 79: 
 80: - **Customizable** – Easily adjust styles, sizes, and behavior to fit your needs.
 81: - **Accessible by default** – Follows best practices for keyboard navigation, ARIA roles, and screen reader support.
 82: - **Composable** – Designed to work seamlessly with other components and patterns.
 83: - **Type-safe** – Ships with comprehensive TypeScript types for maximum safety and autocomplete.
 84: - **Theming support** – Integrates with your design tokens or theme system.
 85: - **Lightweight** – Minimal dependencies and optimized for performance.
 86: - **SSR/SSG ready** – Works with server-side and static rendering frameworks.
 87: - **Well-documented** – Includes clear usage examples and API reference.
 88: 
 89: Tailor this list to your specific component. Highlight what makes it unique or especially useful for developers.
 90: 
 91: ### Examples
 92: 
 93: Demonstrate the component's flexibility with practical examples:
 94: 
 95: - **Variants** - Different visual styles or sizes available
 96: - **States** - Loading, disabled, error, or success states
 97: - **Advanced Usage** - Complex scenarios and edge cases
 98: - **Composition** - How the component works with other components
 99: - **Responsive Behavior** - How it adapts to different screen sizes
100: 
101: Each example should include both the rendered output and the corresponding code.
102: 
103: ### Props and API Reference
104: 
105: Document all available props, methods, and configuration options. Consider grouping related props together and highlighting commonly used ones. For each prop, include:
106: 
107: - **Name** - The prop identifier
108: - **Type** - TypeScript type definition
109: - **Default** - Default value if not specified
110: - **Required** - Whether the prop is mandatory
111: - **Description** - What the prop does and when to use it
112: 
113: <Callout>
114:   If you're using Fumadocs, you might consider using [Auto Type
115:   Table](https://fumadocs.dev/docs/ui/components/auto-type-table) to ensure
116:   accuracy and reduce maintenance burden.
117: </Callout>
118: 
119: ### Accessibility
120: 
121: Document how your component supports accessibility features:
122: 
123: - Keyboard navigation patterns
124: - ARIA attributes and roles
125: - Screen reader support
126: - Focus management
127: - Color contrast considerations
128: 
129: ### Changelog and Versioning
130: 
131: It can be useful to maintain a changelog on each component documentation page covering:
132: 
133: - Version numbers following semantic versioning
134: - New features and enhancements
135: - Bug fixes
136: - Breaking changes
137: - Migration guides for major version updates
138: 
139: Help users understand what changed between versions and how to upgrade safely. Include code examples showing before/after patterns for breaking changes.
140: 
141: <Callout>
142:   If your syntax highlighting framework supports it (like Shiki), you might want
143:   to use a [diff transformer
144:   notation](https://shiki.style/packages/transformers#transformernotationdiff)
145:   to show the changes between versions.
146: </Callout>
147: 
148: ## Best Practices
149: 
150: - Keep documentation up-to-date with code changes
151: - Use real-world examples that solve actual problems
152: - Include common pitfalls and troubleshooting tips
153: - Provide performance considerations when relevant
154: - Link to related components and patterns
155: - Make all code examples runnable and tested
````

## File: components/guides/building-components/references/marketplaces.mdx
````markdown
  1: ---
  2: title: Marketplaces
  3: description: Using component marketplaces to share your components.
  4: type: conceptual
  5: summary: Centralized platforms like 21st.dev for publishing, discovering, and installing UI components with built-in previews and community feedback.
  6: prerequisites:
  7:   - /registry
  8: related:
  9:   - /npm
 10:   - /docs
 11: ---
 12: 
 13: Component marketplaces represent another new paradigm in how developers share and discover UI components. Platforms like [21st.dev](https://21st.dev) have emerged as centralized hubs where creators can publish components and consumers can discover, preview, and install them seamlessly.
 14: 
 15: These marketplaces combine the accessibility of registries with the discoverability of traditional package repositories, creating vibrant ecosystems for component sharing.
 16: 
 17: ## How Marketplaces Work
 18: 
 19: When you publish to a marketplace, the platform typically:
 20: 
 21: 1. **Hosts your component code** - No need to manage your own infrastructure
 22: 2. **Provides a unified CLI** - Users install components through the marketplace's tooling
 23: 3. **Generates previews** - Live demos and interactive examples are created automatically
 24: 4. **Handles discovery** - Search, categories, and recommendations surface relevant components
 25: 
 26: For example, installing from 21st.dev uses the familiar shadcn CLI pattern:
 27: 
 28: ```bash title="Terminal"
 29: npx shadcn@latest add https://21st.dev/r/haydenbleasel/dialog-stack
 30: ```
 31: 
 32: The marketplace handles serving the component metadata and source code, making the installation process seamless.
 33: 
 34: ## Benefits of Component Marketplaces
 35: 
 36: Marketplaces offer unique advantages that neither registries nor npm packages can match on their own.
 37: 
 38: ### For Component Authors
 39: 
 40: #### Distribution Without Infrastructure
 41: 
 42: Publishing to a marketplace eliminates infrastructure concerns. You don't need to setup hosting for your components, or manage CDN distribution.
 43: 
 44: The marketplace handles all of this, letting you focus on creating great components.
 45: 
 46: #### Built-in Audience
 47: 
 48: Marketplaces aggregate demand. When developers visit 21st.dev or similar platforms, they're actively looking for components. Your work gets discovered organically through search, categories, and recommendations.
 49: 
 50: This built-in traffic means you don't need to market your components independently.
 51: 
 52: #### Monetization Opportunities
 53: 
 54: Some marketplaces enable creators to monetize their work through premium component tiers, sponsorship programs, usage-based pricing, and one-time purchase models.
 55: 
 56: This creates sustainable incentives for maintaining high-quality components.
 57: 
 58: #### Community Feedback
 59: 
 60: Marketplaces typically include rating systems, comment sections, usage analytics, and issue tracking.
 61: 
 62: This feedback loop helps you understand how developers use your components and what improvements they need.
 63: 
 64: ### For Component Consumers
 65: 
 66: #### Curated Discovery
 67: 
 68: Unlike searching through GitHub or npm, marketplaces offer curated experiences:
 69: 
 70: ```
 71: Browse by category:
 72: ├── Marketing
 73: │   ├── Heroes
 74: │   ├── Pricing
 75: │   └── Testimonials
 76: ├── Application
 77: │   ├── Dashboards
 78: │   ├── Forms
 79: │   └── Data Display
 80: └── E-commerce
 81:     ├── Product Cards
 82:     ├── Cart
 83:     └── Checkout
 84: ```
 85: 
 86: This organization makes finding the right component significantly faster.
 87: 
 88: #### Quality Assurance
 89: 
 90: Many marketplaces implement review processes. Components might go through code quality checks, accessibility audits, performance testing, and documentation review.
 91: 
 92: This curation ensures a baseline quality that self-published components might lack.
 93: 
 94: #### Unified Tooling
 95: 
 96: Using a single CLI for all marketplace components simplifies workflow. You can install any component from the marketplace using the same command:
 97: 
 98: ```bash title="Terminal"
 99: npx shadcn@latest add https://21st.dev/r/<author>/<component>
100: ```
101: 
102: ## Challenges of Marketplaces
103: 
104: While marketplaces offer compelling benefits, they also introduce unique challenges.
105: 
106: ### For Authors
107: 
108: #### Competition and Visibility
109: 
110: In a crowded marketplace, standing out becomes difficult. You're competing with hundreds of similar components, established creators with followings, featured or sponsored content, and algorithm-driven recommendations.
111: 
112: Success requires more than just good code - you need compelling previews, excellent documentation, and often, active promotion.
113: 
114: #### Platform Dependency
115: 
116: Publishing on a marketplace means accepting their terms of service, revenue sharing models, technical requirements, and review processes.
117: 
118: If the platform changes policies or shuts down, your distribution channel disappears.
119: 
120: #### Quality Pressure
121: 
122: Marketplace users expect polished, production-ready components. This means comprehensive documentation, multiple demo variations, responsive design, cross-browser testing, and accessibility compliance.
123: 
124: Meeting these expectations requires significant time investment beyond just writing component code.
125: 
126: ### For Consumers
127: 
128: #### Variable Quality
129: 
130: Despite review processes, marketplace quality varies wildly. You might encounter abandoned components with outdated dependencies, poorly documented code, components that work in demos but break in production, and inconsistent coding styles across different authors.
131: 
132: Due diligence is still required when selecting components.
133: 
134: #### Lock-in Concerns
135: 
136: While marketplaces use standard tools like the shadcn CLI, they might introduce proprietary metadata formats, custom configuration requirements, and platform-specific dependencies.
137: 
138: This can make migrating away from the marketplace difficult.
139: 
140: #### Discovery Paradox
141: 
142: Too much choice can be paralyzing. When searching for a button component, finding 200 options doesn't necessarily help. You need to evaluate multiple similar components, compare subtle differences, assess long-term maintainability, and consider author reputation.
143: 
144: This evaluation process can take longer than building the component yourself.
````

## File: components/guides/building-components/references/npm.mdx
````markdown
  1: ---
  2: title: NPM
  3: description: How to publish your components to NPM.
  4: type: guide
  5: summary: Publishing component libraries to npm with versioned distribution, Tailwind configuration, TypeScript support, and package.json setup.
  6: prerequisites:
  7:   - /registry
  8: related:
  9:   - /marketplaces
 10:   - /docs
 11: ---
 12: 
 13: NPM packages represent the traditional approach to distributing component libraries. While [registries](registry.mdx) have gained popularity for their flexibility, npm publishing remains a powerful option with distinct advantages for certain use cases.
 14: 
 15: The fundamental difference between npm packages and registries lies in how they distribute code and manage ownership.
 16: 
 17: ## Package Model
 18: 
 19: When you publish components as an npm package, you're distributing pre-built, versioned code that users install as a dependency:
 20: 
 21: ```bash title="Terminal"
 22: npm install @acme/ui-components
 23: ```
 24: 
 25: ```tsx title="MyApp.tsx"
 26: import { Button } from "@acme/ui-components";
 27: 
 28: // Component is imported from node_modules
 29: // Source code is not directly editable
 30: ```
 31: 
 32: This offers several compelling advantages that make them the right choice for many component libraries.
 33: 
 34: ### Version Management
 35: 
 36: As the package author, you control versioning and updates. Users can lock to specific versions, ensuring stability:
 37: 
 38: ```json
 39: {
 40:   "dependencies": {
 41:     "@acme/ui-components": "^2.1.0"
 42:   }
 43: }
 44: ```
 45: 
 46: This centralized version control means you can push updates, security patches, and new features that users receive through standard dependency updates.
 47: 
 48: ### Simplified Installation
 49: 
 50: NPM packages provide a frictionless installation experience. A single command adds your entire component library:
 51: 
 52: ```bash
 53: npm install @acme/ui-components
 54: ```
 55: 
 56: No need to manually copy files, manage dependencies, or configure build tools. Everything works out of the box.
 57: 
 58: ### Dependency Resolution
 59: 
 60: NPM automatically handles transitive dependencies. If your components require specific versions of React, Framer Motion, or other libraries, npm resolves these dependencies automatically, preventing version conflicts.
 61: 
 62: ### TypeScript Support
 63: 
 64: Published packages can include pre-built type definitions, providing immediate TypeScript support without additional configuration:
 65: 
 66: ```json
 67: {
 68:   "types": "./dist/index.d.ts",
 69:   "exports": {
 70:     ".": {
 71:       "types": "./dist/index.d.ts",
 72:       "import": "./dist/index.js"
 73:     }
 74:   }
 75: }
 76: ```
 77: 
 78: ## Limitations of NPM Packages
 79: 
 80: While npm packages excel in distribution, they come with trade-offs that registries specifically address.
 81: 
 82: ### Source Code Ownership
 83: 
 84: The most significant limitation is the lack of source code access. Users cannot:
 85: 
 86: - Modify component behavior directly
 87: - Fix bugs without waiting for updates
 88: - Customize implementation details
 89: - Remove unused code
 90: 
 91: This creates a dependency relationship where users must rely on the package maintainer for all changes.
 92: 
 93: ### Customization Constraints
 94: 
 95: Tweaking components requires working within the exposed API. While you can provide props for customization:
 96: 
 97: ```tsx
 98: <Button variant="primary" size="large" className="custom-styles" />
 99: ```
100: 
101: Users cannot fundamentally alter how the component works without forking the entire package.
102: 
103: ### Bundle Size
104: 
105: NPM packages include all components, even if users only need a subset. While tree-shaking helps, it's not always perfect, potentially adding unnecessary weight to applications.
106: 
107: ## CSS and Tailwind Configuration
108: 
109: One critical consideration when publishing Tailwind-based components via npm is ensuring styles work correctly in the consuming application.
110: 
111: By default, Tailwind only generates styles for classes it finds in your project files. It doesn't look inside `node_modules`, which means your component styles won't be included.
112: 
113: To fix this, users need to add a `@source` directive to their Tailwind configuration, telling it to scan your package for class names:
114: 
115: ```css title="globals.css"
116: @import "tailwindcss";
117: 
118: /* Tell Tailwind to look for classes in your package */
119: @source "../node_modules/@acme/ui-components";
120: ```
121: 
122: Always document this requirement prominently in your package README.
123: 
124: ## Publishing Your Component Library
125: 
126: To publish your components to npm, you need a properly configured `package.json` which might look like this:
127: 
128: ```json title="package.json"
129: {
130:   "name": "@acme/ui-components",
131:   "version": "1.0.0",
132:   "description": "A collection of accessible React components",
133:   "main": "./dist/index.js",
134:   "module": "./dist/index.mjs",
135:   "types": "./dist/index.d.ts",
136:   "exports": {
137:     ".": {
138:       "types": "./dist/index.d.ts",
139:       "import": "./dist/index.mjs",
140:       "require": "./dist/index.js"
141:     },
142:     "./styles.css": "./dist/styles.css"
143:   },
144:   "files": ["dist"],
145:   "scripts": {
146:     "build": "tsup",
147:     "prepublishOnly": "npm run build"
148:   },
149:   "peerDependencies": {
150:     "react": "^18.0.0",
151:     "react-dom": "^18.0.0"
152:   },
153:   "dependencies": {
154:     "clsx": "^2.0.0",
155:     "tailwind-merge": "^2.0.0"
156:   },
157:   "devDependencies": {
158:     "tsup": "^8.0.0",
159:     "typescript": "^5.0.0"
160:   }
161: }
162: ```
163: 
164: NPM packages remain a vital part of the component ecosystem. While registries offer compelling benefits for source code ownership and customization, npm packages provide stability, version management, and ease of use that many teams require.
165: 
166: The key is understanding your users' needs and choosing the distribution method that best serves them. Sometimes, that means offering both options and letting developers choose what works best for their project.
````

## File: components/guides/building-components/references/polymorphism.mdx
````markdown
  1: ---
  2: title: Polymorphism
  3: description: How to use the `as` prop to change the rendered HTML element while preserving component functionality.
  4: type: reference
  5: summary: The as prop pattern for polymorphic components, compared with Radix UI's Slot-based asChild approach with TypeScript best practices.
  6: prerequisites:
  7:   - /composition
  8:   - /types
  9: related:
 10:   - /as-child
 11:   - /accessibility
 12: ---
 13: 
 14: The `as` prop is a fundamental pattern in modern React component libraries that allows you to change the underlying HTML element or component that gets rendered.
 15: 
 16: Popularized by libraries like [Styled Components](https://styled-components.com/), [Emotion](https://emotion.sh/), and [Chakra UI](https://chakra-ui.com/), this pattern provides flexibility in choosing semantic HTML while maintaining component styling and behavior.
 17: 
 18: The `as` prop enables polymorphic components - components that can render as different element types while preserving their core functionality:
 19: 
 20: ```tsx
 21: <Button as="a" href="/home">
 22:   Go Home
 23: </Button>
 24: 
 25: <Button as="button" type="submit">
 26:   Submit Form
 27: </Button>
 28: 
 29: <Button as="div" role="button" tabIndex={0}>
 30:   Custom Element
 31: </Button>
 32: ```
 33: 
 34: ## Understanding `as`
 35: 
 36: The `as` prop allows you to override the default element type of a component. Instead of being locked into a specific HTML element, you can adapt the component to render as any valid HTML tag or even another React component.
 37: 
 38: For example:
 39: 
 40: ```tsx
 41: // Default renders as a div
 42: <Box>Content</Box>
 43: 
 44: // Renders as a section
 45: <Box as="section">Content</Box>
 46: 
 47: // Renders as a nav
 48: <Box as="nav">Content</Box>
 49: ```
 50: 
 51: This renders different HTML elements:
 52: 
 53: ```html
 54: <!-- Default -->
 55: <div>Content</div>
 56: 
 57: <!-- With as="section" -->
 58: <section>Content</section>
 59: 
 60: <!-- With as="nav" -->
 61: <nav>Content</nav>
 62: ```
 63: 
 64: ## Implementation Methods
 65: 
 66: There are two main approaches to implementing polymorphic components: a manual implementation and using Radix UI's `Slot` component.
 67: 
 68: ### Manual Implementation
 69: 
 70: The `as` prop implementation uses dynamic component rendering:
 71: 
 72: ```tsx
 73: // Simplified implementation
 74: function Component({ as: Element = "div", children, ...props }) {
 75:   return <Element {...props}>{children}</Element>;
 76: }
 77: 
 78: // More complete implementation with TypeScript
 79: type PolymorphicProps<E extends React.ElementType> = {
 80:   as?: E;
 81:   children?: React.ReactNode;
 82: } & React.ComponentPropsWithoutRef<E>;
 83: 
 84: function Component<E extends React.ElementType = "div">({
 85:   as,
 86:   children,
 87:   ...props
 88: }: PolymorphicProps<E>) {
 89:   const Element = as || "div";
 90:   return <Element {...props}>{children}</Element>;
 91: }
 92: ```
 93: 
 94: The component:
 95: 
 96: 1. Accepts an `as` prop with a default element type
 97: 2. Uses the provided element or fallback to default
 98: 3. Spreads all other props to the rendered element
 99: 4. Maintains type safety with TypeScript generics
100: 
101: ### Using Radix UI Slot
102: 
103: [Radix UI](https://www.radix-ui.com/) provides a `Slot` component that offers a more powerful alternative to the `as` prop pattern. Instead of just changing the element type, `Slot` merges props with the child component, enabling composition patterns.
104: 
105: First, install the package:
106: 
107: ```package-install
108: npm install @radix-ui/react-slot
109: ```
110: 
111: The `asChild` pattern uses a boolean prop instead of specifying the element type:
112: 
113: ```tsx
114: import { Slot } from "@radix-ui/react-slot";
115: import { cva, type VariantProps } from "class-variance-authority";
116: 
117: const itemVariants = cva("rounded-lg border p-4", {
118:   variants: {
119:     variant: {
120:       default: "bg-white",
121:       primary: "bg-blue-500 text-white",
122:     },
123:     size: {
124:       default: "h-10 px-4",
125:       sm: "h-8 px-3",
126:       lg: "h-12 px-6",
127:     },
128:   },
129:   defaultVariants: {
130:     variant: "default",
131:     size: "default",
132:   },
133: });
134: 
135: function Item({
136:   className,
137:   variant = "default",
138:   size = "default",
139:   asChild = false,
140:   ...props
141: }: React.ComponentProps<"div"> &
142:   VariantProps<typeof itemVariants> & { asChild?: boolean }) {
143:   const Comp = asChild ? Slot : "div";
144:   return (
145:     <Comp
146:       data-slot="item"
147:       data-variant={variant}
148:       data-size={size}
149:       className={cn(itemVariants({ variant, size, className }))}
150:       {...props}
151:     />
152:   );
153: }
154: ```
155: 
156: Now you can use it in two ways:
157: 
158: ```tsx
159: // Default: renders as a div
160: <Item variant="primary">Content</Item>
161: 
162: // With asChild: merges props with child component
163: <Item variant="primary" asChild>
164:   <a href="/home">Link with Item styles</a>
165: </Item>
166: ```
167: 
168: The `Slot` component:
169: 
170: 1. Clones the child element
171: 2. Merges the component's props (className, data attributes, etc.) with the child's props
172: 3. Forwards refs correctly
173: 4. Handles event handler composition
174: 
175: ### Comparison: `as` vs `asChild`
176: 
177: **`as` prop (manual implementation):**
178: 
179: ```tsx
180: // Explicit element type
181: <Button as="a" href="/home">Link Button</Button>
182: <Button as="button" type="submit">Submit Button</Button>
183: 
184: // Simple, predictable API
185: // Limited to element types
186: ```
187: 
188: **`asChild` with Slot:**
189: 
190: ```tsx
191: // Implicit from child
192: <Button asChild>
193:   <a href="/home">Link Button</a>
194: </Button>
195: 
196: <Button asChild>
197:   <button type="submit">Submit Button</button>
198: </Button>
199: 
200: // More flexible composition
201: // Works with any component
202: // Better prop merging
203: ```
204: 
205: **Key differences:**
206: 
207: | Feature                   | `as` prop           | `asChild` + Slot                 |
208: | ------------------------- | ------------------- | -------------------------------- |
209: | **API Style**             | `<Button as="a">`   | `<Button asChild><a /></Button>` |
210: | **Element Type**          | Specified in prop   | Inferred from child              |
211: | **Component Composition** | Limited             | Full support                     |
212: | **Prop Merging**          | Basic spread        | Intelligent merging              |
213: | **Ref Forwarding**        | Manual setup needed | Built-in                         |
214: | **Event Handlers**        | May conflict        | Composed correctly               |
215: | **Library Size**          | No dependency       | Requires `@radix-ui/react-slot`  |
216: 
217: ### When to Use Each Approach
218: 
219: **Use `as` prop when:**
220: 
221: - You want a simpler API surface
222: - You're primarily switching between HTML elements
223: - You want to avoid additional dependencies
224: - The component is simple and doesn't need complex prop merging
225: 
226: **Use `asChild` + Slot when:**
227: 
228: - You need to compose with other components
229: - You want automatic prop merging behavior
230: - You're building a component library similar to Radix UI or shadcn/ui
231: - You need reliable ref forwarding across different component types
232: 
233: ## Key Benefits
234: 
235: ### 1. Semantic HTML Flexibility
236: 
237: The `as` prop ensures you can always use the most semantically appropriate HTML element:
238: 
239: ```tsx
240: // Navigation container
241: <Container as="nav" className="navigation">
242:   <NavItems />
243: </Container>
244: 
245: // Main content area
246: <Container as="main" className="content">
247:   <Article />
248: </Container>
249: 
250: // Sidebar
251: <Container as="aside" className="sidebar">
252:   <Widgets />
253: </Container>
254: ```
255: 
256: ### 2. Component Reusability
257: 
258: One component can serve multiple purposes without creating variants:
259: 
260: ```tsx
261: // Text component used for different elements
262: <Text as="h1" size="2xl">Page Title</Text>
263: <Text as="p" size="md">Body paragraph</Text>
264: <Text as="span" size="sm">Inline text</Text>
265: <Text as="label" size="sm">Form label</Text>
266: ```
267: 
268: ### 3. Accessibility Improvements
269: 
270: Choose elements that provide the best accessibility for each context:
271: 
272: ```tsx
273: // Link that looks like a button
274: <Button as="a" href="/signup">
275:   Sign Up Now
276: </Button>
277: 
278: // Button that submits a form
279: <Button as="button" type="submit">
280:   Submit
281: </Button>
282: 
283: // Heading with button styles
284: <Button as="h2" role="presentation">
285:   Section Title
286: </Button>
287: ```
288: 
289: ### 4. Style System Integration
290: 
291: Maintain consistent styling while changing elements:
292: 
293: ```tsx
294: const Card = styled.div`
295:   padding: 1rem;
296:   border-radius: 8px;
297:   background: white;
298:   box-shadow: 0 2px 4px rgba(0,0,0,0.1);
299: `;
300: 
301: // Same styles, different elements
302: <Card as="article">Article content</Card>
303: <Card as="section">Section content</Card>
304: <Card as="li">List item content</Card>
305: ```
306: 
307: ## Common Use Cases
308: 
309: ### Typography Components
310: 
311: Create flexible text components:
312: 
313: ```tsx
314: function Text({
315:   as: Element = 'span',
316:   variant = 'body',
317:   ...props
318: }) {
319:   const className = cn(
320:     'text-base',
321:     variant === 'heading' && 'text-2xl font-bold',
322:     variant === 'body' && 'text-base',
323:     variant === 'caption' && 'text-sm text-gray-600',
324:     props.className
325:   );
326: 
327:   return <Element className={className} {...props} />;
328: }
329: 
330: // Usage
331: <Text as="h1" variant="heading">Title</Text>
332: <Text as="p" variant="body">Paragraph</Text>
333: <Text as="figcaption" variant="caption">Caption</Text>
334: ```
335: 
336: ### Layout Components
337: 
338: Build semantic layouts:
339: 
340: ```tsx
341: function Flex({ as: Element = 'div', ...props }) {
342:   return (
343:     <Element
344:       className={cn('flex', props.className)}
345:       {...props}
346:     />
347:   );
348: }
349: 
350: // Semantic HTML
351: <Flex as="header" className="justify-between">
352:   <Logo />
353:   <Navigation />
354: </Flex>
355: 
356: <Flex as="main" className="flex-col">
357:   <Content />
358: </Flex>
359: ```
360: 
361: ### Interactive Elements
362: 
363: Handle different interaction types:
364: 
365: ```tsx
366: function Clickable({ as: Element = 'button', ...props }) {
367:   const isButton = Element === 'button';
368:   const isAnchor = Element === 'a';
369: 
370:   return (
371:     <Element
372:       role={!isButton && !isAnchor ? 'button' : undefined}
373:       tabIndex={!isButton && !isAnchor ? 0 : undefined}
374:       {...props}
375:     />
376:   );
377: }
378: 
379: // Various clickable elements
380: <Clickable as="button" onClick={handleClick}>Button</Clickable>
381: <Clickable as="a" href="/link">Link</Clickable>
382: <Clickable as="div" onClick={handleClick}>Div Button</Clickable>
383: ```
384: 
385: ## TypeScript Best Practices
386: 
387: ### Generic Component Types
388: 
389: Create fully type-safe polymorphic components:
390: 
391: ```tsx
392: type PolymorphicRef<E extends React.ElementType> =
393:   React.ComponentPropsWithRef<E>["ref"];
394: 
395: type PolymorphicProps<E extends React.ElementType, Props = {}> = Props &
396:   Omit<React.ComponentPropsWithoutRef<E>, keyof Props> & {
397:     as?: E;
398:   };
399: 
400: // Component with full type safety
401: function Component<E extends React.ElementType = "div">({
402:   as,
403:   ...props
404: }: PolymorphicProps<E, { customProp?: string }>) {
405:   const Element = as || "div";
406:   return <Element {...props} />;
407: }
408: ```
409: 
410: ### Inferring Props
411: 
412: Automatically infer props based on the element:
413: 
414: ```tsx
415: // Props are inferred from the element type
416: <Component as="a" href="/home">Home</Component>  // ✅ href is valid
417: <Component as="div" href="/home">Home</Component> // ❌ TS error: href not valid on div
418: 
419: <Component as="button" type="submit">Submit</Component> // ✅ type is valid
420: <Component as="span" type="submit">Submit</Component>   // ❌ TS error
421: ```
422: 
423: ### Discriminated Unions
424: 
425: Use discriminated unions for element-specific props:
426: 
427: ```tsx
428: type ButtonProps =
429:   | { as: "button"; type?: "submit" | "button" | "reset" }
430:   | { as: "a"; href: string; target?: string }
431:   | { as: "div"; role: "button"; tabIndex: number };
432: 
433: function Button(props: ButtonProps & { children: React.ReactNode }) {
434:   const Element = props.as;
435:   return <Element {...props} />;
436: }
437: ```
438: 
439: ## Best Practices
440: 
441: ### 1. Default to Semantic Elements
442: 
443: Choose meaningful defaults that represent the most common use case:
444: 
445: ```tsx
446: // ✅ Good defaults
447: function Article({ as: Element = "article", ...props }) {}
448: function Navigation({ as: Element = "nav", ...props }) {}
449: function Heading({ as: Element = "h2", ...props }) {}
450: 
451: // ❌ Too generic
452: function Component({ as: Element = "div", ...props }) {}
453: ```
454: 
455: ### 2. Document Valid Elements
456: 
457: Clearly specify which elements are supported:
458: 
459: ```tsx
460: interface BoxProps {
461:   /**
462:    * The HTML element to render as
463:    * @default 'div'
464:    * @example 'section', 'article', 'aside', 'main'
465:    */
466:   as?: "div" | "section" | "article" | "aside" | "main" | "header" | "footer";
467: }
468: ```
469: 
470: ### 3. Validate Element Appropriateness
471: 
472: Warn when inappropriate elements are used:
473: 
474: ```tsx
475: function Button({ as: Element = "button", ...props }) {
476:   if (__DEV__ && Element === "div" && !props.role) {
477:     console.warn(
478:       'Button: When using as="div", provide role="button" for accessibility',
479:     );
480:   }
481: 
482:   return <Element {...props} />;
483: }
484: ```
485: 
486: ### 4. Handle Event Handlers Properly
487: 
488: Ensure event handlers work across different elements:
489: 
490: ```tsx
491: function Interactive({ as: Element = "button", onClick, ...props }) {
492:   const handleKeyDown = (e: React.KeyboardEvent) => {
493:     if (Element !== "button" && (e.key === "Enter" || e.key === " ")) {
494:       onClick?.(e as any);
495:     }
496:   };
497: 
498:   return (
499:     <Element
500:       onClick={onClick}
501:       onKeyDown={Element !== "button" ? handleKeyDown : undefined}
502:       {...props}
503:     />
504:   );
505: }
506: ```
507: 
508: ## Common Pitfalls
509: 
510: ### Invalid HTML Nesting
511: 
512: Be careful about HTML nesting rules:
513: 
514: ```tsx
515: // ❌ Invalid - button inside button
516: <Button as="button">
517:   <Button as="button">Nested</Button>
518: </Button>
519: 
520: // ❌ Invalid - div inside p
521: <Text as="p">
522:   <Box as="div">Invalid nesting</Box>
523: </Text>
524: 
525: // ✅ Valid nesting
526: <Text as="div">
527:   <Box as="div">Valid nesting</Box>
528: </Text>
529: ```
530: 
531: ### Missing Accessibility Attributes
532: 
533: Remember to add appropriate ARIA attributes:
534: 
535: ```tsx
536: // ❌ Missing accessibility
537: <Box as="nav">
538:   <MenuItems />
539: </Box>
540: 
541: // ✅ Proper accessibility
542: <Box as="nav" aria-label="Main navigation">
543:   <MenuItems />
544: </Box>
545: ```
546: 
547: ### Type Safety Loss
548: 
549: Avoid using overly permissive types:
550: 
551: ```tsx
552: // ❌ Too permissive - no type safety
553: function Component({ as: Element = "div", ...props }: any) {
554:   return <Element {...props} />;
555: }
556: 
557: // ✅ Type safe
558: function Component<E extends React.ElementType = "div">({
559:   as,
560:   ...props
561: }: PolymorphicProps<E>) {
562:   const Element = as || "div";
563:   return <Element {...props} />;
564: }
565: ```
566: 
567: ### Performance Considerations
568: 
569: Be aware of re-render implications:
570: 
571: ```tsx
572: // ❌ Creates new component on every render
573: function Parent() {
574:   const CustomDiv = (props) => <div {...props} />;
575:   return <Component as={CustomDiv} />;
576: }
577: 
578: // ✅ Stable component reference
579: const CustomDiv = (props) => <div {...props} />;
580: function Parent() {
581:   return <Component as={CustomDiv} />;
582: }
583: ```
````

## File: components/guides/building-components/references/principles.mdx
````markdown
 1: ---
 2: title: Core Principles
 3: description: When building modern UI components, it's important to keep these core principles in mind.
 4: type: conceptual
 5: summary: The foundational values behind the specification including composability, accessibility, customizability, performance, and transparency.
 6: prerequisites:
 7:   - /definitions
 8: related:
 9:   - /composition
10:   - /accessibility
11: ---
12: 
13: ## Composability and Reusability
14: 
15: Favor composition over inheritance – build components that can be combined and nested to create more complex UIs, rather than relying on deep class hierarchies.
16: 
17: Composable components expose a clear API (via props/slots) that allows developers to customize behavior and appearance by plugging in child elements or callbacks.
18: 
19: This makes components highly reusable in different contexts. (React’s design reinforces this: “Props and composition give you all the flexibility you need to customize a component’s look and behavior in an explicit and safe way.”)
20: 
21: ## Accessible by Default
22: 
23: Components must be usable by all users. Use semantic HTML elements appropriate to the component’s role (e.g. `<button>` for clickable actions, `<ul>/<li>` for lists, etc.) and augment with WAI-ARIA attributes when necessary.
24: 
25: Ensure keyboard navigation and focus management are supported (for example, arrow-key navigation in menus, focus traps in modals). Each component should adhere to accessibility standards and guidelines out of the box.
26: 
27: This means providing proper ARIA roles/states and testing with screen readers. Accessibility is not optional – it’s a baseline feature of every component.
28: 
29: ## Customizability and Theming
30: 
31: A component should be easy to restyle or adapt to different design requirements. Avoid hard-coding visual styles that cannot be overridden.
32: 
33: Provide mechanisms for theming and styling, such as CSS variables, clearly documented class names, or style props. Ideally, components come with sensible default styling but allow developers to customize appearance with minimal effort (for example, by passing a className or using design tokens).
34: 
35: This principle ensures components can fit into any brand or design system without “fighting” against default styles.
36: 
37: ## Lightweight and Performant
38: 
39: Components should be as lean as possible in terms of assets and dependencies. Avoid bloating a component with large library dependencies or overly complex logic, especially if that logic isn’t always needed.
40: 
41: Strive for good performance (both rendering and interaction) by minimizing unnecessary re-renders and using efficient algorithms for heavy tasks. If a component is data-intensive (like a large list or table), consider patterns like virtualization or incremental rendering, but keep such features optional.
42: 
43: Lightweight components are easier to maintain and faster for end users.
44: 
45: ## Transparency and Code Ownership
46: 
47: In open-source, consumers often benefit from having full visibility and control of component code. This spec encourages an “open-source first” mindset: components should not be black boxes.
48: 
49: When developers import or copy your component, they should be able to inspect how it works and modify it if needed. This principle underlies the emerging “copy-and-paste” distribution model (discussed later) where developers integrate component code directly into their projects.
50: 
51: By giving users ownership of the code, you increase trust and allow deeper customization.
52: 
53: Even if you distribute via a package, embrace transparency by providing source maps, readable code, and thorough documentation.
54: 
55: ## Well-documented and DX-Friendly
56: 
57: A great component is not just code – it comes with clear documentation and examples. From a developer experience (DX) perspective, your components should be easy to learn and integrate.
58: 
59: Document each component’s purpose, props, and usage examples. Include notes on accessibility (like keyboard controls or ARIA attributes used) and any customization options.
60: 
61: Good documentation reduces misuse and lowers the barrier for adoption. We will cover documentation expectations in the Publish section, but it’s listed here as a principle because planning for good documentation and DX should happen during the design/build phase.
````

## File: components/guides/building-components/references/registry.mdx
````markdown
  1: ---
  2: title: Registry
  3: description: Understand the concept of component registries, how they work, and why they're revolutionizing how developers share and discover UI components.
  4: type: conceptual
  5: summary: What component registries are, their source-code distribution model, and how to create one using the shadcn ecosystem.
  6: related:
  7:   - /npm
  8:   - /marketplaces
  9:   - /docs
 10: ---
 11: 
 12: Component registries are a way to share and discover UI components. Popularized by [shadcn/ui](https://ui.shadcn.com), they allow you to discover and copy components directly into your projects.
 13: 
 14: Registries represent a fundamental shift in how developers share and discover UI components. Unlike traditional npm packages, registries rely on an open source model and work through downloading the source code to your project.
 15: 
 16: ## What Makes a Registry?
 17: 
 18: ### 1. Source Code Distribution
 19: 
 20: Unlike npm packages that distribute compiled code, registries distribute source code:
 21: 
 22: ```typescript
 23: // Traditional npm package
 24: import { Button } from "some-ui-library";
 25: 
 26: // Registry-based component
 27: // Copy source from registry into your project
 28: // src/components/ui/button.tsx contains the full source
 29: import { Button } from "@/components/ui/button";
 30: ```
 31: 
 32: ### 2. Metadata and Configuration
 33: 
 34: Good registries include rich metadata about components like the name, description, dependencies, and category.
 35: 
 36: ```json
 37: {
 38:   "name": "announcement",
 39:   "type": "registry:component",
 40:   "description": "A compound badge component designed to display announcements with theming support",
 41:   "dependencies": ["class-variance-authority", "lucide-react"],
 42:   "registryDependencies": ["badge"],
 43:   "files": [
 44:     {
 45:       "type": "registry:component",
 46:       "content": "..."
 47:     }
 48:   ],
 49:   "category": "ui"
 50: }
 51: ```
 52: 
 53: ### 3. Preview and Documentation
 54: 
 55: While not downloaded, registry websites typically provide:
 56: 
 57: - Live component previews
 58: - Interactive examples
 59: - Detailed documentation
 60: - Code snippets ready to copy
 61: 
 62: ## Registry Architecture Benefits
 63: 
 64: Component registries offer significant advantages for both authors and users, streamlining the process of sharing and adopting UI components.
 65: 
 66: ### For Authors
 67: 
 68: For component authors, registries make distribution remarkably simple. Once a component is created, it can be added to the registry, making it instantly accessible to users without the need for complex publishing steps. This ease of distribution accelerates the feedback loop and encourages rapid iteration.
 69: 
 70: Version control is another key benefit. Registries typically track component versions, changelogs, and compatibility information. For example, a component entry might specify its current version, highlight recent changes such as improved accessibility or new features, and indicate which versions of shadcn/ui it supports. This transparency helps maintainers communicate updates and ensures users can select components that fit their project requirements.
 71: 
 72: Community engagement is also enhanced through registries. Authors can receive direct feedback from users, who are able to report issues, request features, and contribute to collaborative improvements. This fosters a more interactive and responsive development environment, benefiting both creators and consumers.
 73: 
 74: ### For Consumers
 75: 
 76: From the perspective of component users, registries greatly improve the discovery process. Users can browse components by category, utilize search functionality, view popularity metrics, and explore related components, making it easier to find exactly what they need for their projects.
 77: 
 78: Before integrating a component, users can preview it in action, experiment with different variants, and review its behavior and code quality. This ability to evaluate components beforehand reduces risk and increases confidence in adoption.
 79: 
 80: Perhaps most importantly, registries empower users with true ownership. Instead of being locked into a dependency, users copy the source code directly into their projects. This means they can modify components as needed, avoid dependency management headaches, and retain full control over their codebase.
 81: 
 82: ## Creating a Registry
 83: 
 84: You can create a simple registry quite quickly. Practically speaking, you only need 3 core elements:
 85: 
 86: ### 1. Components
 87: 
 88: Create a component, or set of components, that you want to share. Make sure you have the source code for the components, and that they are well-documented and easy to understand.
 89: 
 90: Consider adding things like Markdown documentation, example implementations, and a way to preview the component.
 91: 
 92: ### 2. A public endpoint
 93: 
 94: Create a public endpoint that serves the components. This can be a simple JSON file, or a more complex website. As long as it is public and accessible, you can use any endpoint you want.
 95: 
 96: ### 3. CLI
 97: 
 98: Create a CLI that allows you to install the components into your project. This can be as simple as a single command, like `npx myregistry add button`, or a more complex command with options and flags.
 99: 
100: ## Using the shadcn Registry
101: 
102: Building your own registry is a fantastic way to share your components with the community, but it requires a lot of effort and maintenance. If you just want to share a component or two, you can use the shadcn/ui ecosystem - registry, CLI and variables.
103: 
104: Let's see how we can publish a `MetricCard` component live in less than 5 minutes using [Vercel](https://vercel.com)'s static hosting.
105: 
106: ### Step 1: Create a Folder
107: 
108: Make a folder with this structure:
109: 
110: ```
111: my-component/
112: ├── public/
113: │   └── metric-card.json
114: └── vercel.json
115: ```
116: 
117: Put your registry item JSON (e.g. `metric-card.json`) in the `public/` folder.
118: 
119: ### Step 2: Add a `vercel.json`
120: 
121: Create a `vercel.json` file next to `public/` with the following:
122: 
123: ```json title="vercel.json"
124: {
125:   "headers": [
126:     {
127:       "source": "/(.*).json",
128:       "headers": [
129:         {
130:           "key": "Access-Control-Allow-Origin",
131:           "value": "*"
132:         },
133:         {
134:           "key": "Content-Type",
135:           "value": "application/json"
136:         }
137:       ]
138:     }
139:   ]
140: }
141: ```
142: 
143: This ensures your JSON is served with the correct CORS and content headers.
144: 
145: ### Step 3: Deploy to Vercel
146: 
147: From the root of your folder, run:
148: 
149: ```bash
150: vercel --prod
151: ```
152: 
153: and answer the prompts to deploy your project.
154: 
155: When it's done, your file will be live at something like:
156: 
157: ```
158: https://your-project-name.vercel.app/metric-card.json
159: ```
160: 
161: ### Step 4: Install the Component
162: 
163: Anyone can now run:
164: 
165: ```bash
166: npx shadcn@latest add https://your-project-name.vercel.app/metric-card.json
167: ```
168: 
169: No npm package, no build step, no complexity.
````

## File: components/guides/building-components/references/state.mdx
````markdown
 1: ---
 2: title: State
 3: description: How to manage state in a component, as well as merging controllable and uncontrolled state.
 4: type: reference
 5: summary: Controlled vs uncontrolled state patterns and merging both modes with useControllableState from Radix UI.
 6: prerequisites:
 7:   - /composition
 8:   - /types
 9: related:
10:   - /as-child
11: ---
12: 
13: Building flexible components that work in both controlled and uncontrolled modes is a hallmark of professional components.
14: 
15: ## Uncontrolled State
16: 
17: Uncontrolled state is when the component manages its own state internally. This is the default usage pattern for most components.
18: 
19: For example, here's a simple `Stepper` component that manages its own state internally:
20: 
21: ```tsx title="stepper.tsx"
22: import { useState } from "react";
23: 
24: export const Stepper = () => {
25:   const [value, setValue] = useState(0);
26: 
27:   return (
28:     <div>
29:       <p>{value}</p>
30:       <button onClick={() => setValue(value + 1)}>Increment</button>
31:     </div>
32:   );
33: };
34: ```
35: 
36: ## Controlled State
37: 
38: Controlled state is when the component's state is managed by the parent component. Rather than keeping track of the state internally, we delegate this responsibility to the parent component.
39: 
40: Let's rework the `Stepper` component to be controlled by the parent component:
41: 
42: ```tsx title="stepper.tsx"
43: type StepperProps = {
44:   value: number;
45:   setValue: (value: number) => void;
46: };
47: 
48: export const Stepper = ({ value, setValue }: StepperProps) => (
49:   <div>
50:     <p>{value}</p>
51:     <button onClick={() => setValue(value + 1)}>Increment</button>
52:   </div>
53: );
54: ```
55: 
56: ## Merging states
57: 
58: The best components support both controlled and uncontrolled state. This allows the component to be used in a variety of scenarios, and to be easily customized.
59: 
60: [Radix UI](https://www.radix-ui.com/) maintain an internal utility for merging controllable and uncontrolled state called [`use-controllable-state`](https://github.com/radix-ui/primitives/tree/main/packages/react/use-controllable-state). While not intended for public use, registries like [Kibo UI](https://www.kibo-ui.com) have implemented this utility to build their own Radix-like components.
61: 
62: Let's install the hook:
63: 
64: ```package-install
65: npm install @radix-ui/react-use-controllable-state
66: ```
67: 
68: This lightweight hook gives you the same state management patterns used internally by Radix UI's component library, ensuring your components behave consistently with industry standards.
69: 
70: The hook accepts three main parameters and returns a tuple with the current value and setter. Let's use it to merge the controlled and uncontrolled state of the `Stepper` component:
71: 
72: ```tsx title="stepper.tsx"
73: import { useControllableState } from "@radix-ui/react-use-controllable-state";
74: 
75: type StepperProps = {
76:   value: number;
77:   defaultValue: number;
78:   onValueChange: (value: number) => void;
79: };
80: 
81: export const Stepper = ({
82:   value: controlledValue,
83:   defaultValue,
84:   onValueChange,
85: }: StepperProps) => {
86:   const [value, setValue] = useControllableState({
87:     prop: controlledValue, // The controlled value prop
88:     defaultProp: defaultValue, // Default value for uncontrolled mode
89:     onChange: onValueChange, // Called when value changes
90:   });
91: 
92:   return (
93:     <div>
94:       <p>{value}</p>
95:       <button onClick={() => setValue(value + 1)}>Increment</button>
96:     </div>
97:   );
98: };
99: ```
````

## File: components/guides/building-components/references/styling.mdx
````markdown
  1: ---
  2: title: Styling
  3: description: Conditional and composable styling with Tailwind classes.
  4: type: guide
  5: summary: Using tailwind-merge, clsx, the cn utility, and Class Variance Authority for conditional and composable component styling.
  6: prerequisites:
  7:   - /composition
  8: related:
  9:   - /design-tokens
 10:   - /data-attributes
 11: ---
 12: 
 13: Modern component libraries need flexible styling systems that can handle complex requirements without sacrificing developer experience. The combination of Tailwind CSS with intelligent class merging has emerged as a powerful pattern for building customizable components.
 14: 
 15: This approach solves the fundamental tension between providing sensible defaults and allowing complete customization - a challenge that has plagued component libraries for years.
 16: 
 17: ## The problem with traditional styling
 18: 
 19: Traditional CSS approaches often lead to specificity wars, style conflicts, and unpredictable overrides. When you pass `className="bg-blue-500"` to a component that already has `bg-red-500`, which one wins?
 20: 
 21: Without proper handling, both classes apply and the result depends on a lot of factors - CSS source order, the specificity of the classes, the bundler's class merging algorithm, etc.
 22: 
 23: ## Merging classes intelligently
 24: 
 25: The `tailwind-merge` library solves this by understanding Tailwind's class structure and intelligently resolving conflicts. When two classes target the same CSS property, it keeps only the last one.
 26: 
 27: ```tsx title="Without tailwind-merge"
 28: // Both bg-red-500 and bg-blue-500 apply - unpredictable result
 29: <Button className="bg-blue-500" />
 30: // Renders: className="bg-red-500 bg-blue-500"
 31: ```
 32: 
 33: ```tsx title="With tailwind-merge"
 34: import { twMerge } from "tailwind-merge";
 35: 
 36: // bg-blue-500 wins as it comes last
 37: const className = twMerge("bg-red-500", "bg-blue-500");
 38: // Returns: "bg-blue-500"
 39: ```
 40: 
 41: This works for all Tailwind utilities:
 42: 
 43: ```tsx
 44: twMerge("px-4 py-2", "px-8"); // Returns: "py-2 px-8"
 45: twMerge("text-sm", "text-lg"); // Returns: "text-lg"
 46: twMerge("hover:bg-red-500", "hover:bg-blue-500"); // Returns: "hover:bg-blue-500"
 47: ```
 48: 
 49: The library understands Tailwind's modifier system too:
 50: 
 51: ```tsx
 52: // Modifiers are handled correctly
 53: twMerge("hover:bg-red-500 focus:bg-red-500", "hover:bg-blue-500");
 54: // Returns: "focus:bg-red-500 hover:bg-blue-500"
 55: ```
 56: 
 57: ## Conditional classes
 58: 
 59: Often you need to apply classes conditionally based on props or state. The `clsx` library provides a clean API for this:
 60: 
 61: ```tsx title="Using clsx"
 62: import clsx from "clsx";
 63: 
 64: // Basic conditionals
 65: clsx("base", isActive && "active");
 66: // Returns: "base active" (if isActive is true)
 67: 
 68: // Object syntax
 69: clsx("base", {
 70:   active: isActive,
 71:   disabled: isDisabled,
 72: });
 73: 
 74: // Arrays
 75: clsx(["base", isLarge ? "text-lg" : "text-sm"]);
 76: 
 77: // Mixed
 78: clsx(
 79:   "base",
 80:   ["array-item"],
 81:   { "object-conditional": true },
 82:   isActive && "conditional",
 83: );
 84: ```
 85: 
 86: A common pattern is to merge a default set of classes with incoming props, as well as any custom logic we have:
 87: 
 88: ```tsx title="component.tsx"
 89: const Component = ({ className, ...props }: ComponentProps) => {
 90:   const [isOpen, setIsOpen] = useState(false);
 91: 
 92:   return (
 93:     <div
 94:       className={cn(
 95:         "rounded-lg border bg-white shadow-sm",
 96:         isOpen && "bg-blue-500",
 97:         className,
 98:       )}
 99:       {...props}
100:     />
101:   );
102: };
103: ```
104: 
105: ## The `cn` utility function
106: 
107: The `cn` function, popularized by [shadcn/ui](https://ui.shadcn.com/), combines `clsx` and `tailwind-merge` to give you both conditional logic and intelligent merging:
108: 
109: ```tsx title="lib/utils.ts"
110: import { type ClassValue, clsx } from "clsx";
111: import { twMerge } from "tailwind-merge";
112: 
113: export function cn(...inputs: ClassValue[]) {
114:   return twMerge(clsx(inputs));
115: }
116: ```
117: 
118: The power comes from the ordering - base styles first, conditionals second, user overrides last. This ensures predictable behavior while maintaining full customization.
119: 
120: ## Class Variance Authority (CVA)
121: 
122: For complex components with many variants, manually managing conditional classes becomes unwieldy. [Class Variance Authority (CVA)](https://cva.style/docs) provides a declarative API for defining component variants.
123: 
124: For example, here's an extract from the [Button](https://ui.shadcn.com/docs/components/button) component from shadcn/ui:
125: 
126: ```tsx title="@/components/ui/button.tsx"
127: const buttonVariants = cva(
128:   "inline-flex items-center justify-center gap-2 whitespace-nowrap rounded-md text-sm font-medium transition-all disabled:pointer-events-none disabled:opacity-50 [&_svg]:pointer-events-none [&_svg:not([class*='size-'])]:size-4 shrink-0 [&_svg]:shrink-0 outline-none focus-visible:border-ring focus-visible:ring-ring/50 focus-visible:ring-[3px] aria-invalid:ring-destructive/20 dark:aria-invalid:ring-destructive/40 aria-invalid:border-destructive",
129:   {
130:     variants: {
131:       variant: {
132:         default: "bg-primary text-primary-foreground hover:bg-primary/90",
133:         destructive:
134:           "bg-destructive text-white hover:bg-destructive/90 focus-visible:ring-destructive/20 dark:focus-visible:ring-destructive/40 dark:bg-destructive/60",
135:         outline:
136:           "border bg-background shadow-xs hover:bg-accent hover:text-accent-foreground dark:bg-input/30 dark:border-input dark:hover:bg-input/50",
137:         secondary:
138:           "bg-secondary text-secondary-foreground hover:bg-secondary/80",
139:         ghost:
140:           "hover:bg-accent hover:text-accent-foreground dark:hover:bg-accent/50",
141:         link: "text-primary underline-offset-4 hover:underline",
142:       },
143:       size: {
144:         default: "h-9 px-4 py-2 has-[>svg]:px-3",
145:         sm: "h-8 rounded-md gap-1.5 px-3 has-[>svg]:px-2.5",
146:         lg: "h-10 rounded-md px-6 has-[>svg]:px-4",
147:         icon: "size-9",
148:       },
149:     },
150:     defaultVariants: {
151:       variant: "default",
152:       size: "default",
153:     },
154:   },
155: );
156: ```
157: 
158: ## Best practices
159: 
160: ### 1. Order matters
161: 
162: Always apply classes in this order:
163: 
164: 1. Base styles (always applied)
165: 2. Variant styles (based on props)
166: 3. Conditional styles (based on state)
167: 4. User overrides (className prop)
168: 
169: ```tsx
170: className={cn(
171:   'base-styles',            // 1. Base
172:   variant && variantStyles, // 2. Variants
173:   isActive && 'active',     // 3. Conditionals
174:   className                 // 4. User overrides
175: )}
176: ```
177: 
178: ### 2. Document your variants
179: 
180: Use TypeScript and JSDoc to document what each variant does:
181: 
182: ```tsx
183: type ButtonProps = {
184:   /**
185:    * The visual style of the button
186:    * @default "primary"
187:    */
188:   variant?: "primary" | "secondary" | "destructive" | "ghost";
189: 
190:   /**
191:    * The size of the button
192:    * @default "md"
193:    */
194:   size?: "sm" | "md" | "lg";
195: };
196: ```
197: 
198: ### 3. Extract repeated patterns
199: 
200: If you find yourself writing the same conditional logic repeatedly, extract it:
201: 
202: ```tsx title="utils/styles.ts"
203: export const focusRing = 'focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-blue-500';
204: export const disabled = 'disabled:pointer-events-none disabled:opacity-50';
205: 
206: // Use in components
207: className={cn(focusRing, disabled, className)}
208: ```
209: 
210: ## Migration guide
211: 
212: If you're migrating from a different styling approach, here's how to adapt common patterns:
213: 
214: ### From CSS Modules
215: 
216: ```tsx title="Before - CSS Modules"
217: import styles from "./Button.module.css";
218: 
219: <button className={`${styles.button} ${styles[variant]} ${className}`} />;
220: ```
221: 
222: ```tsx title="After - cn + Tailwind"
223: import { cn } from "@/lib/utils";
224: 
225: <button
226:   className={cn(
227:     "px-4 py-2 rounded-lg",
228:     variant === "primary" && "bg-blue-500 text-white",
229:     className,
230:   )}
231: />;
232: ```
233: 
234: ### From styled-components
235: 
236: ```tsx title="Before - styled-components"
237: const Button = styled.button<{ $primary?: boolean }>`
238:   padding: 8px 16px;
239:   background: ${(props) => (props.$primary ? "blue" : "gray")};
240: `;
241: ```
242: 
243: ```tsx title="After - cn + Tailwind"
244: function Button({ primary, className, ...props }) {
245:   return (
246:     <button
247:       className={cn(
248:         "px-4 py-2",
249:         primary ? "bg-blue-500" : "bg-gray-500",
250:         className,
251:       )}
252:       {...props}
253:     />
254:   );
255: }
256: ```
257: 
258: ## Performance considerations
259: 
260: Both `clsx` and `tailwind-merge` are highly optimized, but keep these tips in mind:
261: 
262: 1. **Define variants outside components** - CVA variants should be defined outside the component to avoid recreation on every render.
263: 
264: 2. **Memoize complex computations** - If you have expensive conditional logic, consider memoizing:
265: 
266: ```tsx
267: const className = useMemo(
268:   () => cn(baseStyles, expensiveComputation(props), className),
269:   [props, className],
270: );
271: ```
272: 
273: 3. **Use CSS variables for dynamic values** - Instead of generating classes dynamically, use CSS variables:
274: 
275: ```tsx title="Prefer CSS variables"
276: // Good
277: <div
278:   className="bg-[var(--color)]"
279:   style={{ '--color': dynamicColor } as React.CSSProperties}
280: />
281: 
282: // Avoid
283: <div className={`bg-[${dynamicColor}]`} />
284: ```
285: 
286: The combination of Tailwind CSS, intelligent class merging, and variant APIs provides a robust foundation for component styling. This approach scales from simple buttons to complex design systems while maintaining predictability and developer experience.
````

## File: components/guides/building-components/references/types.mdx
````markdown
  1: ---
  2: title: Types
  3: description: Extending the browser's native HTML elements for maximum customization.
  4: type: reference
  5: summary: Patterns for extending native HTML attributes, single-element wrapping, exporting prop types, and avoiding prop name conflicts.
  6: prerequisites:
  7:   - /composition
  8: related:
  9:   - /as-child
 10:   - /polymorphism
 11:   - /state
 12: ---
 13: 
 14: When building reusable components, proper typing is essential for creating flexible, customizable, and type-safe interfaces. By following established patterns for component types, you can ensure your components are both powerful and easy to use.
 15: 
 16: ## Single Element Wrapping
 17: 
 18: Each exported component should ideally wrap a single HTML or JSX element. This principle is fundamental to creating composable, customizable components.
 19: 
 20: When a component wraps multiple elements, it becomes difficult to customize specific parts without prop drilling or complex APIs. Consider this anti-pattern:
 21: 
 22: ```tsx title="@/components/ui/card.tsx"
 23: const Card = ({ title, description, footer, ...props }) => (
 24:   <div {...props}>
 25:     <div className="card-header">
 26:       <h2>{title}</h2>
 27:       <p>{description}</p>
 28:     </div>
 29:     <div className="card-footer">{footer}</div>
 30:   </div>
 31: );
 32: ```
 33: 
 34: As we discussed in [Composition](composition.mdx), this approach creates several problems:
 35: 
 36: - You can't customize the header styling without adding more props
 37: - You can't control the HTML elements used for title and description
 38: - You're forced into a specific DOM structure
 39: 
 40: Instead, each layer should be its own component. This allows you to customize each layer independently, and to control the exact HTML elements used for the title and description.
 41: 
 42: The benefits of this approach are:
 43: 
 44: - **Maximum customization** - Users can style and modify each layer independently
 45: - **No prop drilling** - Props go directly to the element that needs them
 46: - **Semantic HTML** - Users can see and control the exact DOM structure
 47: - **Better accessibility** - Direct control over ARIA attributes and semantic elements
 48: - **Simpler mental model** - One component = one element
 49: 
 50: ## Extending HTML Attributes
 51: 
 52: Every component should extend the native HTML attributes of the element it wraps. This ensures users have full control over the underlying HTML element.
 53: 
 54: ### Basic Pattern
 55: 
 56: ```tsx
 57: export type CardRootProps = React.ComponentProps<"div"> & {
 58:   // Add your custom props here
 59:   variant?: "default" | "outlined";
 60: };
 61: 
 62: export const CardRoot = ({ variant = "default", ...props }: CardRootProps) => (
 63:   <div {...props} />
 64: );
 65: ```
 66: 
 67: ### Common HTML Attribute Types
 68: 
 69: React provides type definitions for all HTML elements. Use the appropriate one for your component:
 70: 
 71: ```tsx
 72: // For div elements
 73: type DivProps = React.ComponentProps<"div">;
 74: 
 75: // For button elements
 76: type ButtonProps = React.ComponentProps<"button">;
 77: 
 78: // For input elements
 79: type InputProps = React.ComponentProps<"input">;
 80: 
 81: // For form elements
 82: type FormProps = React.ComponentProps<"form">;
 83: 
 84: // For anchor elements
 85: type LinkProps = React.ComponentProps<"a">;
 86: ```
 87: 
 88: ### Handling Different Element Types
 89: 
 90: When a component can render as different elements, use generics or union types:
 91: 
 92: ```tsx
 93: // Using discriminated unions
 94: export type ButtonProps =
 95:   | (React.ComponentProps<"button"> & { asChild?: false })
 96:   | (React.ComponentProps<"div"> & { asChild: true });
 97: 
 98: // Or with a polymorphic approach
 99: export type PolymorphicProps<T extends React.ElementType> = {
100:   as?: T;
101: } & React.ComponentPropsWithoutRef<T>;
102: ```
103: 
104: ### Extending custom components
105: 
106: If you're extending an existing component, you can use the `ComponentProps` type to get the props of the component.
107: 
108: ```tsx title="@/components/ui/share-button.tsx"
109: import type { ComponentProps } from "react";
110: 
111: export type ShareButtonProps = ComponentProps<"button">;
112: 
113: export const ShareButton = (props: ShareButtonProps) => <button {...props} />;
114: ```
115: 
116: ## Exporting Types
117: 
118: Always export your component prop types. This makes them accessible to consumers for various use cases.
119: 
120: Exporting types enables several important patterns:
121: 
122: ```tsx
123: // 1. Extracting specific prop types
124: import type { CardRootProps } from "@/components/ui/card";
125: type variant = CardRootProps["variant"];
126: 
127: // 2. Extending components
128: export type ExtendedCardProps = CardRootProps & {
129:   isLoading?: boolean;
130: };
131: 
132: // 3. Creating wrapper components
133: const MyCard = (props: CardRootProps) => (
134:   <CardRoot {...props} className={cn("my-custom-class", props.className)} />
135: );
136: 
137: // 4. Type-safe prop forwarding
138: function useCardProps(): Partial<CardRootProps> {
139:   return {
140:     variant: "outlined",
141:     className: "custom-card",
142:   };
143: }
144: ```
145: 
146: Your exported types should be named `<ComponentName>Props`. This is a convention that helps other developers understand the purpose of the type.
147: 
148: ## Best Practices
149: 
150: ### 1. Always Spread Props Last
151: 
152: Ensure users can override any default props:
153: 
154: ```tsx
155: // ✅ Good - user props override defaults
156: <div className="default-class" {...props} />
157: 
158: // ❌ Bad - defaults override user props
159: <div {...props} className="default-class" />
160: ```
161: 
162: ### 2. Avoid Prop Name Conflicts
163: 
164: Don't use prop names that conflict with HTML attributes unless intentionally overriding:
165: 
166: ```tsx
167: // ❌ Bad - conflicts with HTML title attribute
168: export type CardProps = React.ComponentProps<"div"> & {
169:   title: string; // This conflicts with the HTML title attribute
170: };
171: 
172: // ✅ Good - use a different name
173: export type CardProps = React.ComponentProps<"div"> & {
174:   heading: string;
175: };
176: ```
177: 
178: ### 3. Document Custom Props
179: 
180: Add JSDoc comments to custom props for better developer experience:
181: 
182: ```tsx
183: export type DialogProps = React.ComponentProps<"div"> & {
184:   /** Whether the dialog is currently open */
185:   open: boolean;
186:   /** Callback when the dialog requests to be closed */
187:   onOpenChange: (open: boolean) => void;
188:   /** Whether to render the dialog in a portal */
189:   modal?: boolean;
190: };
191: ```
````

## File: components/guides/building-components/GUIDE.md
````markdown
 1: ---
 2: name: building-components
 3: description: Guide for building modern, accessible, and composable UI components. Use when building new components, implementing accessibility, creating composable APIs, setting up design tokens, publishing to npm/registry, or writing component documentation.
 4: ---
 5: 
 6: # Building Components
 7: 
 8: ## When to use this skill
 9: 
10: Use when the user is:
11: 
12: - Building new UI components (primitives, components, blocks, templates)
13: - Implementing accessibility features (ARIA, keyboard navigation, focus management)
14: - Creating composable component APIs (slots, render props, controlled/uncontrolled state)
15: - Setting up design tokens and theming systems
16: - Publishing components to npm or a registry
17: - Writing component documentation
18: - Implementing polymorphism or as-child patterns
19: - Working with data attributes for styling/state
20: 
21: ## References
22: 
23: - [definitions.mdx](./references/definitions.mdx) - Artifact taxonomy (primitives, components, blocks, templates)
24: - [principles.mdx](./references/principles.mdx) - Core principles for component design
25: - [accessibility.mdx](./references/accessibility.mdx) - ARIA, keyboard navigation, WCAG compliance
26: - [composition.mdx](./references/composition.mdx) - Composable component patterns
27: - [as-child.mdx](./references/as-child.mdx) - The as-child pattern for element polymorphism
28: - [polymorphism.mdx](./references/polymorphism.mdx) - Polymorphic component patterns
29: - [types.mdx](./references/types.mdx) - TypeScript typing patterns for components
30: - [state.mdx](./references/state.mdx) - Controlled vs uncontrolled state management
31: - [data-attributes.mdx](./references/data-attributes.mdx) - Using data attributes for styling and state
32: - [design-tokens.mdx](./references/design-tokens.mdx) - Design token systems and theming
33: - [styling.mdx](./references/styling.mdx) - Component styling approaches
34: - [registry.mdx](./references/registry.mdx) - shadcn-style registry distribution
35: - [npm.mdx](./references/npm.mdx) - Publishing components to npm
36: - [marketplaces.mdx](./references/marketplaces.mdx) - Component marketplace distribution
37: - [docs.mdx](./references/docs.mdx) - Writing component documentation
````

## File: components/guides/component-architecture/GUIDE.md
````markdown
  1: # Component Architecture Patterns
  2: 
  3: ## Overview
  4: 
  5: Well-architected components are reusable, composable, and maintainable. This guide covers patterns for building flexible component APIs that scale across design systems.
  6: 
  7: ## Compound Components
  8: 
  9: Compound components share implicit state through React context, allowing flexible composition.
 10: 
 11: ```tsx
 12: // Compound component pattern
 13: import * as React from "react";
 14: 
 15: interface AccordionContextValue {
 16:   openItems: Set<string>;
 17:   toggle: (id: string) => void;
 18:   type: "single" | "multiple";
 19: }
 20: 
 21: const AccordionContext = React.createContext<AccordionContextValue | null>(
 22:   null,
 23: );
 24: 
 25: function useAccordionContext() {
 26:   const context = React.useContext(AccordionContext);
 27:   if (!context) {
 28:     throw new Error("Accordion components must be used within an Accordion");
 29:   }
 30:   return context;
 31: }
 32: 
 33: // Root component
 34: interface AccordionProps {
 35:   children: React.ReactNode;
 36:   type?: "single" | "multiple";
 37:   defaultOpen?: string[];
 38: }
 39: 
 40: function Accordion({
 41:   children,
 42:   type = "single",
 43:   defaultOpen = [],
 44: }: AccordionProps) {
 45:   const [openItems, setOpenItems] = React.useState<Set<string>>(
 46:     new Set(defaultOpen),
 47:   );
 48: 
 49:   const toggle = React.useCallback(
 50:     (id: string) => {
 51:       setOpenItems((prev) => {
 52:         const next = new Set(prev);
 53:         if (next.has(id)) {
 54:           next.delete(id);
 55:         } else {
 56:           if (type === "single") {
 57:             next.clear();
 58:           }
 59:           next.add(id);
 60:         }
 61:         return next;
 62:       });
 63:     },
 64:     [type],
 65:   );
 66: 
 67:   return (
 68:     <AccordionContext.Provider value={{ openItems, toggle, type }}>
 69:       <div className="divide-y divide-border">{children}</div>
 70:     </AccordionContext.Provider>
 71:   );
 72: }
 73: 
 74: // Item component
 75: interface AccordionItemProps {
 76:   children: React.ReactNode;
 77:   id: string;
 78: }
 79: 
 80: function AccordionItem({ children, id }: AccordionItemProps) {
 81:   return (
 82:     <AccordionItemContext.Provider value={{ id }}>
 83:       <div className="py-2">{children}</div>
 84:     </AccordionItemContext.Provider>
 85:   );
 86: }
 87: 
 88: // Trigger component
 89: function AccordionTrigger({ children }: { children: React.ReactNode }) {
 90:   const { toggle, openItems } = useAccordionContext();
 91:   const { id } = useAccordionItemContext();
 92:   const isOpen = openItems.has(id);
 93: 
 94:   return (
 95:     <button
 96:       onClick={() => toggle(id)}
 97:       className="flex w-full items-center justify-between py-2 font-medium"
 98:       aria-expanded={isOpen}
 99:     >
100:       {children}
101:       <ChevronDown
102:         className={`h-4 w-4 transition-transform ${isOpen ? "rotate-180" : ""}`}
103:       />
104:     </button>
105:   );
106: }
107: 
108: // Content component
109: function AccordionContent({ children }: { children: React.ReactNode }) {
110:   const { openItems } = useAccordionContext();
111:   const { id } = useAccordionItemContext();
112:   const isOpen = openItems.has(id);
113: 
114:   if (!isOpen) return null;
115: 
116:   return <div className="pb-4 text-muted-foreground">{children}</div>;
117: }
118: 
119: // Export compound component
120: export const AccordionCompound = Object.assign(Accordion, {
121:   Item: AccordionItem,
122:   Trigger: AccordionTrigger,
123:   Content: AccordionContent,
124: });
125: 
126: // Usage
127: function Example() {
128:   return (
129:     <AccordionCompound type="single" defaultOpen={["item-1"]}>
130:       <AccordionCompound.Item id="item-1">
131:         <AccordionCompound.Trigger>Is it accessible?</AccordionCompound.Trigger>
132:         <AccordionCompound.Content>
133:           Yes. It follows WAI-ARIA patterns.
134:         </AccordionCompound.Content>
135:       </AccordionCompound.Item>
136:       <AccordionCompound.Item id="item-2">
137:         <AccordionCompound.Trigger>Is it styled?</AccordionCompound.Trigger>
138:         <AccordionCompound.Content>
139:           Yes. It uses Tailwind CSS.
140:         </AccordionCompound.Content>
141:       </AccordionCompound.Item>
142:     </AccordionCompound>
143:   );
144: }
145: ```
146: 
147: ## Polymorphic Components
148: 
149: Polymorphic components can render as different HTML elements or other components.
150: 
151: ```tsx
152: // Polymorphic component with proper TypeScript support
153: import * as React from "react";
154: 
155: type AsProp<C extends React.ElementType> = {
156:   as?: C;
157: };
158: 
159: type PropsToOmit<C extends React.ElementType, P> = keyof (AsProp<C> & P);
160: 
161: type PolymorphicComponentProp<
162:   C extends React.ElementType,
163:   Props = {},
164: > = React.PropsWithChildren<Props & AsProp<C>> &
165:   Omit<React.ComponentPropsWithoutRef<C>, PropsToOmit<C, Props>>;
166: 
167: type PolymorphicRef<C extends React.ElementType> =
168:   React.ComponentPropsWithRef<C>["ref"];
169: 
170: type PolymorphicComponentPropWithRef<
171:   C extends React.ElementType,
172:   Props = {},
173: > = PolymorphicComponentProp<C, Props> & { ref?: PolymorphicRef<C> };
174: 
175: // Button component
176: interface ButtonOwnProps {
177:   variant?: "default" | "outline" | "ghost";
178:   size?: "sm" | "md" | "lg";
179: }
180: 
181: type ButtonProps<C extends React.ElementType = "button"> =
182:   PolymorphicComponentPropWithRef<C, ButtonOwnProps>;
183: 
184: const Button = React.forwardRef(
185:   <C extends React.ElementType = "button">(
186:     {
187:       as,
188:       variant = "default",
189:       size = "md",
190:       className,
191:       children,
192:       ...props
193:     }: ButtonProps<C>,
194:     ref?: PolymorphicRef<C>,
195:   ) => {
196:     const Component = as || "button";
197: 
198:     const variantClasses = {
199:       default: "bg-primary text-primary-foreground hover:bg-primary/90",
200:       outline: "border border-input bg-background hover:bg-accent",
201:       ghost: "hover:bg-accent hover:text-accent-foreground",
202:     };
203: 
204:     const sizeClasses = {
205:       sm: "h-8 px-3 text-sm",
206:       md: "h-10 px-4 text-sm",
207:       lg: "h-12 px-6 text-base",
208:     };
209: 
210:     return (
211:       <Component
212:         ref={ref}
213:         className={cn(
214:           "inline-flex items-center justify-center rounded-md font-medium transition-colors",
215:           variantClasses[variant],
216:           sizeClasses[size],
217:           className,
218:         )}
219:         {...props}
220:       >
221:         {children}
222:       </Component>
223:     );
224:   },
225: );
226: 
227: Button.displayName = "Button";
228: 
229: // Usage
230: function Example() {
231:   return (
232:     <>
233:       {/* As button (default) */}
234:       <Button variant="default" onClick={() => {}}>
235:         Click me
236:       </Button>
237: 
238:       {/* As anchor link */}
239:       <Button as="a" href="/page" variant="outline">
240:         Go to page
241:       </Button>
242: 
243:       {/* As Next.js Link */}
244:       <Button as={Link} href="/dashboard" variant="ghost">
245:         Dashboard
246:       </Button>
247:     </>
248:   );
249: }
250: ```
251: 
252: ## Slot Pattern
253: 
254: Slots allow users to replace default elements with custom implementations.
255: 
256: ```tsx
257: // Slot pattern for customizable components
258: import * as React from "react";
259: import { Slot } from "@radix-ui/react-slot";
260: 
261: interface ButtonProps extends React.ButtonHTMLAttributes<HTMLButtonElement> {
262:   asChild?: boolean;
263:   variant?: "default" | "outline";
264: }
265: 
266: const Button = React.forwardRef<HTMLButtonElement, ButtonProps>(
267:   ({ asChild = false, variant = "default", className, ...props }, ref) => {
268:     const Comp = asChild ? Slot : "button";
269: 
270:     return (
271:       <Comp
272:         ref={ref}
273:         className={cn(
274:           "inline-flex items-center justify-center rounded-md font-medium",
275:           variant === "default" && "bg-primary text-primary-foreground",
276:           variant === "outline" && "border border-input bg-background",
277:           className,
278:         )}
279:         {...props}
280:       />
281:     );
282:   },
283: );
284: 
285: // Usage - Button styles applied to child element
286: function Example() {
287:   return (
288:     <Button asChild variant="outline">
289:       <a href="/link">I'm a link that looks like a button</a>
290:     </Button>
291:   );
292: }
293: ```
294: 
295: ## Headless Components
296: 
297: Headless components provide behavior without styling, enabling complete visual customization.
298: 
299: ```tsx
300: // Headless toggle hook
301: import * as React from "react";
302: 
303: interface UseToggleProps {
304:   defaultPressed?: boolean;
305:   pressed?: boolean;
306:   onPressedChange?: (pressed: boolean) => void;
307: }
308: 
309: function useToggle({
310:   defaultPressed = false,
311:   pressed: controlledPressed,
312:   onPressedChange,
313: }: UseToggleProps = {}) {
314:   const [uncontrolledPressed, setUncontrolledPressed] =
315:     React.useState(defaultPressed);
316: 
317:   const isControlled = controlledPressed !== undefined;
318:   const pressed = isControlled ? controlledPressed : uncontrolledPressed;
319: 
320:   const toggle = React.useCallback(() => {
321:     if (!isControlled) {
322:       setUncontrolledPressed((prev) => !prev);
323:     }
324:     onPressedChange?.(!pressed);
325:   }, [isControlled, pressed, onPressedChange]);
326: 
327:   return {
328:     pressed,
329:     toggle,
330:     buttonProps: {
331:       role: "switch" as const,
332:       "aria-checked": pressed,
333:       onClick: toggle,
334:     },
335:   };
336: }
337: 
338: // Headless listbox hook
339: interface UseListboxProps<T> {
340:   items: T[];
341:   defaultSelectedIndex?: number;
342:   onSelect?: (item: T, index: number) => void;
343: }
344: 
345: function useListbox<T>({
346:   items,
347:   defaultSelectedIndex = -1,
348:   onSelect,
349: }: UseListboxProps<T>) {
350:   const [selectedIndex, setSelectedIndex] =
351:     React.useState(defaultSelectedIndex);
352:   const [highlightedIndex, setHighlightedIndex] = React.useState(-1);
353: 
354:   const select = React.useCallback(
355:     (index: number) => {
356:       setSelectedIndex(index);
357:       onSelect?.(items[index], index);
358:     },
359:     [items, onSelect],
360:   );
361: 
362:   const handleKeyDown = React.useCallback(
363:     (event: React.KeyboardEvent) => {
364:       switch (event.key) {
365:         case "ArrowDown":
366:           event.preventDefault();
367:           setHighlightedIndex((prev) =>
368:             prev < items.length - 1 ? prev + 1 : prev,
369:           );
370:           break;
371:         case "ArrowUp":
372:           event.preventDefault();
373:           setHighlightedIndex((prev) => (prev > 0 ? prev - 1 : prev));
374:           break;
375:         case "Enter":
376:         case " ":
377:           event.preventDefault();
378:           if (highlightedIndex >= 0) {
379:             select(highlightedIndex);
380:           }
381:           break;
382:         case "Home":
383:           event.preventDefault();
384:           setHighlightedIndex(0);
385:           break;
386:         case "End":
387:           event.preventDefault();
388:           setHighlightedIndex(items.length - 1);
389:           break;
390:       }
391:     },
392:     [items.length, highlightedIndex, select],
393:   );
394: 
395:   return {
396:     selectedIndex,
397:     highlightedIndex,
398:     select,
399:     setHighlightedIndex,
400:     listboxProps: {
401:       role: "listbox" as const,
402:       tabIndex: 0,
403:       onKeyDown: handleKeyDown,
404:     },
405:     getOptionProps: (index: number) => ({
406:       role: "option" as const,
407:       "aria-selected": index === selectedIndex,
408:       onClick: () => select(index),
409:       onMouseEnter: () => setHighlightedIndex(index),
410:     }),
411:   };
412: }
413: ```
414: 
415: ## Variant System with CVA
416: 
417: Class Variance Authority (CVA) provides type-safe variant management.
418: 
419: ```tsx
420: import { cva, type VariantProps } from 'class-variance-authority';
421: import { cn } from '@/lib/utils';
422: 
423: // Define variants
424: const badgeVariants = cva(
425:   // Base classes
426:   'inline-flex items-center rounded-full border px-2.5 py-0.5 text-xs font-semibold transition-colors',
427:   {
428:     variants: {
429:       variant: {
430:         default: 'border-transparent bg-primary text-primary-foreground',
431:         secondary: 'border-transparent bg-secondary text-secondary-foreground',
432:         destructive: 'border-transparent bg-destructive text-destructive-foreground',
433:         outline: 'text-foreground',
434:         success: 'border-transparent bg-green-500 text-white',
435:         warning: 'border-transparent bg-amber-500 text-white',
436:       },
437:       size: {
438:         sm: 'text-xs px-2 py-0.5',
439:         md: 'text-sm px-2.5 py-0.5',
440:         lg: 'text-sm px-3 py-1',
441:       },
442:     },
443:     compoundVariants: [
444:       // Outline variant with sizes
445:       {
446:         variant: 'outline',
447:         size: 'lg',
448:         className: 'border-2',
449:       },
450:     ],
451:     defaultVariants: {
452:       variant: 'default',
453:       size: 'md',
454:     },
455:   }
456: );
457: 
458: // Component with variants
459: interface BadgeProps
460:   extends React.HTMLAttributes<HTMLDivElement>,
461:     VariantProps<typeof badgeVariants> {}
462: 
463: function Badge({ className, variant, size, ...props }: BadgeProps) {
464:   return (
465:     <div className={cn(badgeVariants({ variant, size, className }))} {...props} />
466:   );
467: }
468: 
469: // Usage
470: <Badge variant="success" size="lg">Active</Badge>
471: <Badge variant="destructive">Error</Badge>
472: <Badge variant="outline">Draft</Badge>
473: ```
474: 
475: ## Responsive Variants
476: 
477: ```tsx
478: import { cva } from "class-variance-authority";
479: 
480: // Responsive variant configuration
481: const containerVariants = cva("mx-auto w-full px-4", {
482:   variants: {
483:     size: {
484:       sm: "max-w-screen-sm",
485:       md: "max-w-screen-md",
486:       lg: "max-w-screen-lg",
487:       xl: "max-w-screen-xl",
488:       full: "max-w-full",
489:     },
490:     padding: {
491:       none: "px-0",
492:       sm: "px-4 md:px-6",
493:       md: "px-4 md:px-8 lg:px-12",
494:       lg: "px-6 md:px-12 lg:px-20",
495:     },
496:   },
497:   defaultVariants: {
498:     size: "lg",
499:     padding: "md",
500:   },
501: });
502: 
503: // Responsive prop pattern
504: interface ResponsiveValue<T> {
505:   base?: T;
506:   sm?: T;
507:   md?: T;
508:   lg?: T;
509:   xl?: T;
510: }
511: 
512: function getResponsiveClasses<T extends string>(
513:   prop: T | ResponsiveValue<T> | undefined,
514:   classMap: Record<T, string>,
515:   responsiveClassMap: Record<string, Record<T, string>>,
516: ): string {
517:   if (!prop) return "";
518: 
519:   if (typeof prop === "string") {
520:     return classMap[prop];
521:   }
522: 
523:   return Object.entries(prop)
524:     .map(([breakpoint, value]) => {
525:       if (breakpoint === "base") {
526:         return classMap[value as T];
527:       }
528:       return responsiveClassMap[breakpoint]?.[value as T];
529:     })
530:     .filter(Boolean)
531:     .join(" ");
532: }
533: ```
534: 
535: ## Composition Patterns
536: 
537: ### Render Props
538: 
539: ```tsx
540: interface DataListProps<T> {
541:   items: T[];
542:   renderItem: (item: T, index: number) => React.ReactNode;
543:   renderEmpty?: () => React.ReactNode;
544:   keyExtractor: (item: T) => string;
545: }
546: 
547: function DataList<T>({
548:   items,
549:   renderItem,
550:   renderEmpty,
551:   keyExtractor,
552: }: DataListProps<T>) {
553:   if (items.length === 0 && renderEmpty) {
554:     return <>{renderEmpty()}</>;
555:   }
556: 
557:   return (
558:     <ul className="space-y-2">
559:       {items.map((item, index) => (
560:         <li key={keyExtractor(item)}>{renderItem(item, index)}</li>
561:       ))}
562:     </ul>
563:   );
564: }
565: 
566: // Usage
567: <DataList
568:   items={users}
569:   keyExtractor={(user) => user.id}
570:   renderItem={(user) => <UserCard user={user} />}
571:   renderEmpty={() => <EmptyState message="No users found" />}
572: />;
573: ```
574: 
575: ### Children as Function
576: 
577: ```tsx
578: interface DisclosureProps {
579:   children: (props: { isOpen: boolean; toggle: () => void }) => React.ReactNode;
580:   defaultOpen?: boolean;
581: }
582: 
583: function Disclosure({ children, defaultOpen = false }: DisclosureProps) {
584:   const [isOpen, setIsOpen] = React.useState(defaultOpen);
585:   const toggle = () => setIsOpen((prev) => !prev);
586: 
587:   return <>{children({ isOpen, toggle })}</>;
588: }
589: 
590: // Usage
591: <Disclosure>
592:   {({ isOpen, toggle }) => (
593:     <>
594:       <button onClick={toggle}>{isOpen ? "Close" : "Open"}</button>
595:       {isOpen && <div>Content</div>}
596:     </>
597:   )}
598: </Disclosure>;
599: ```
600: 
601: ## Best Practices
602: 
603: 1. **Prefer Composition**: Build complex components from simple primitives
604: 2. **Use Controlled/Uncontrolled Pattern**: Support both modes for flexibility
605: 3. **Forward Refs**: Always forward refs to root elements
606: 4. **Spread Props**: Allow custom props to pass through
607: 5. **Provide Defaults**: Set sensible defaults for optional props
608: 6. **Type Everything**: Use TypeScript for prop validation
609: 7. **Document Variants**: Show all variant combinations in Storybook
610: 8. **Test Accessibility**: Verify keyboard navigation and screen reader support
611: 
612: ## Resources
613: 
614: - [Radix UI Primitives](https://www.radix-ui.com/primitives)
615: - [Headless UI](https://headlessui.com/)
616: - [Class Variance Authority](https://cva.style/docs)
617: - [React Aria](https://react-spectrum.adobe.com/react-aria/)
````

## File: components/guides/component-dependency-audit/GUIDE.md
````markdown
 1: # Component dependency audit
 2: 
 3: Use this guide for inventorying component dependencies, shared primitives, version divergence, migration impact, and dependency manifest review. It is a newly authored workflow, not a recovered upstream guide.
 4: 
 5: ## Audit workflow
 6: 
 7: 1. Identify the audit scope: applications, packages, component directories, entry points, frameworks, and the baseline or proposed migration. Record the repository revision and available evidence.
 8: 2. Inventory dependencies from package manifests, lockfiles, imports, re-exports, aliases, registry metadata, and build manifests where available. Resolve aliases and workspace packages using the actual project configuration. Include peer dependencies and distinguish runtime from development dependencies.
 9: 3. Map component consumers to shared primitives, tokens, providers, and external packages. Distinguish direct dependencies from transitive ones; preserve unknown relationships rather than guessing. Follow re-exports and wrapper components to identify the actual implementation. Note dynamic imports and other discovery limitations.
10: 4. Compare versions using resolved lockfile versions where possible. Flag multiple versions, unsatisfied peer ranges, incompatible APIs, duplicate primitives, circular dependencies, and obsolete imports. Multiple versions are evidence of divergence, not automatically a conflict; verify compatibility and impact.
11: 5. For a migration, identify affected consumers, shared dependencies, public exports, accessibility behavior, styling contracts, and required tests. Prioritize by verified impact and confidence. Consult [architecture](../component-architecture/GUIDE.md) and [distribution](../../references/distribution.md) for related guidance.
12: 6. Report findings with evidence paths, dependency identity, version, classification, consumer, impact, priority, and recommended remediation. Separate confirmed findings from hypotheses. Do not modify dependencies during a read-only audit. For authorized changes, verify build, types, tests, and representative component behavior.
13: 
14: ## Bundled SPFx manifest examples
15: 
16: - [react-news.json](react-news.json) (also supplied under the identical filename alias `SP-News-Webpart.json`, deduplicated).
17: - [React-News-Webpart.json](React-News-Webpart.json).
18: - [SharePoint-News-Webpart.json](SharePoint-News-Webpart.json).
19: 
20: These historical examples describe SharePoint Framework bundles; they are not a current package compatibility baseline or a generic npm lockfile.
21: 
22: Parse each document's `bundles` object, then each bundle's `dependencies` array. Record `componentId`, `componentName`, `componentVersion`, and `isDirectDependency`. Preserve the source filename and bundle key. Group by component ID and compare names and versions across bundles; separately flag same-name/different-ID cases for investigation. Treat `isDirectDependency: false` as indirect within the manifest's scope, not as proof of a specific parent dependency. The flat list does not establish full dependency paths. Report absent fields or contradictory records and retain source evidence. Compare with current project manifests before making any migration recommendation.
23: 
24: ## Deliverable
25: 
26: Provide scope and evidence, a dependency inventory, shared primitive/consumer relationships, version and compatibility findings, migration impact, prioritized remediation, and verification status. Explicitly distinguish missing evidence from confirmed absence.
````

## File: components/guides/component-dependency-audit/React-News-Webpart.json
````json
  1: {
  2:   "bundles": {
  3:     "share-point-news-webpart": {
  4:       "dependencies": [
  5:         {
  6:           "componentId": "f9e737b7-f0df-4597-ba8c-3060f82380db",
  7:           "componentName": "@microsoft/sp-property-pane",
  8:           "componentVersion": "1.12.1",
  9:           "isDirectDependency": true
 10:         },
 11:         {
 12:           "componentId": "1c6c9123-7aac-41f3-a376-3caea41ed83f",
 13:           "componentName": "@microsoft/sp-loader",
 14:           "componentVersion": "1.12.1",
 15:           "isDirectDependency": false
 16:         },
 17:         {
 18:           "componentId": "8217e442-8ed3-41fd-957d-b112e841286a",
 19:           "componentName": "@ms/sp-telemetry",
 20:           "componentVersion": "0.19.2",
 21:           "isDirectDependency": false
 22:         },
 23:         {
 24:           "componentId": "e40f8203-b39d-425a-a957-714852e33b79",
 25:           "componentName": "@microsoft/sp-dynamic-data",
 26:           "componentVersion": "1.12.1",
 27:           "isDirectDependency": false
 28:         },
 29:         {
 30:           "componentId": "73e1dc6c-8441-42cc-ad47-4bd3659f8a3a",
 31:           "componentName": "@microsoft/sp-lodash-subset",
 32:           "componentVersion": "1.12.1",
 33:           "isDirectDependency": false
 34:         },
 35:         {
 36:           "componentId": "7263c7d0-1d6a-45ec-8d85-d4d1d234171b",
 37:           "componentName": "@microsoft/sp-core-library",
 38:           "componentVersion": "1.12.1",
 39:           "isDirectDependency": false
 40:         },
 41:         {
 42:           "componentId": "01c4df03-e775-48cb-aa14-171ee5199a15",
 43:           "componentName": "tslib",
 44:           "componentVersion": "1.10.0",
 45:           "isDirectDependency": false
 46:         },
 47:         {
 48:           "componentId": "2e09fb9b-13bb-48f2-859f-97d6fff71176",
 49:           "componentName": "@ms/odsp-core-bundle",
 50:           "componentVersion": "1.1.13",
 51:           "isDirectDependency": false
 52:         },
 53:         {
 54:           "componentId": "78359e4b-07c2-43c6-8d0b-d060b4d577e8",
 55:           "componentName": "@microsoft/sp-diagnostics",
 56:           "componentVersion": "1.12.1",
 57:           "isDirectDependency": false
 58:         },
 59:         {
 60:           "componentId": "1c4541f7-5c31-41aa-9fa8-fbc9dc14c0a8",
 61:           "componentName": "@microsoft/sp-page-context",
 62:           "componentVersion": "1.12.1",
 63:           "isDirectDependency": false
 64:         },
 65:         {
 66:           "componentId": "229b8d08-79f3-438b-8c21-4613fc877abd",
 67:           "componentName": "@microsoft/load-themed-styles",
 68:           "componentVersion": "0.1.2",
 69:           "isDirectDependency": false
 70:         },
 71:         {
 72:           "componentId": "c07208f0-ea3b-4c1a-9965-ac1b825211a6",
 73:           "componentName": "@microsoft/sp-http",
 74:           "componentVersion": "1.12.1",
 75:           "isDirectDependency": false
 76:         },
 77:         {
 78:           "componentId": "974a7777-0990-4136-8fa6-95d80114c2e0",
 79:           "componentName": "@microsoft/sp-webpart-base",
 80:           "componentVersion": "1.12.1",
 81:           "isDirectDependency": true
 82:         },
 83:         {
 84:           "componentId": "467dc675-7cc5-4709-8aac-78e3b71bd2f6",
 85:           "componentName": "@microsoft/sp-component-base",
 86:           "componentVersion": "1.12.1",
 87:           "isDirectDependency": false
 88:         },
 89:         {
 90:           "componentId": "0d910c1c-13b9-4e1c-9aa4-b008c5e42d7d",
 91:           "componentName": "react",
 92:           "componentVersion": "16.9.0",
 93:           "isDirectDependency": false
 94:         },
 95:         {
 96:           "componentId": "0d910c1c-13b9-4e1c-9aa4-b008c5e42d7d",
 97:           "componentName": "react",
 98:           "componentVersion": "16.8.5",
 99:           "isDirectDependency": true
100:         },
101:         {
102:           "componentId": "aa0a46ec-1505-43cd-a44a-93f3a5aa460a",
103:           "componentName": "react-dom",
104:           "componentVersion": "16.9.0",
105:           "isDirectDependency": false
106:         },
107:         {
108:           "componentId": "aa0a46ec-1505-43cd-a44a-93f3a5aa460a",
109:           "componentName": "react-dom",
110:           "componentVersion": "16.8.5",
111:           "isDirectDependency": true
112:         }
113:       ]
114:     }
115:   }
116: }
````

## File: components/guides/component-dependency-audit/react-news.json
````json
  1: {
  2:   "bundles": {
  3:     "react-news-webpart": {
  4:       "dependencies": [
  5:         {
  6:           "componentId": "f9e737b7-f0df-4597-ba8c-3060f82380db",
  7:           "componentName": "@microsoft/sp-property-pane",
  8:           "componentVersion": "1.12.1",
  9:           "isDirectDependency": true
 10:         },
 11:         {
 12:           "componentId": "1c6c9123-7aac-41f3-a376-3caea41ed83f",
 13:           "componentName": "@microsoft/sp-loader",
 14:           "componentVersion": "1.12.1",
 15:           "isDirectDependency": false
 16:         },
 17:         {
 18:           "componentId": "8217e442-8ed3-41fd-957d-b112e841286a",
 19:           "componentName": "@ms/sp-telemetry",
 20:           "componentVersion": "0.19.2",
 21:           "isDirectDependency": false
 22:         },
 23:         {
 24:           "componentId": "e40f8203-b39d-425a-a957-714852e33b79",
 25:           "componentName": "@microsoft/sp-dynamic-data",
 26:           "componentVersion": "1.12.1",
 27:           "isDirectDependency": false
 28:         },
 29:         {
 30:           "componentId": "73e1dc6c-8441-42cc-ad47-4bd3659f8a3a",
 31:           "componentName": "@microsoft/sp-lodash-subset",
 32:           "componentVersion": "1.12.1",
 33:           "isDirectDependency": false
 34:         },
 35:         {
 36:           "componentId": "7263c7d0-1d6a-45ec-8d85-d4d1d234171b",
 37:           "componentName": "@microsoft/sp-core-library",
 38:           "componentVersion": "1.12.1",
 39:           "isDirectDependency": false
 40:         },
 41:         {
 42:           "componentId": "01c4df03-e775-48cb-aa14-171ee5199a15",
 43:           "componentName": "tslib",
 44:           "componentVersion": "1.10.0",
 45:           "isDirectDependency": false
 46:         },
 47:         {
 48:           "componentId": "2e09fb9b-13bb-48f2-859f-97d6fff71176",
 49:           "componentName": "@ms/odsp-core-bundle",
 50:           "componentVersion": "1.1.13",
 51:           "isDirectDependency": false
 52:         },
 53:         {
 54:           "componentId": "78359e4b-07c2-43c6-8d0b-d060b4d577e8",
 55:           "componentName": "@microsoft/sp-diagnostics",
 56:           "componentVersion": "1.12.1",
 57:           "isDirectDependency": false
 58:         },
 59:         {
 60:           "componentId": "1c4541f7-5c31-41aa-9fa8-fbc9dc14c0a8",
 61:           "componentName": "@microsoft/sp-page-context",
 62:           "componentVersion": "1.12.1",
 63:           "isDirectDependency": false
 64:         },
 65:         {
 66:           "componentId": "229b8d08-79f3-438b-8c21-4613fc877abd",
 67:           "componentName": "@microsoft/load-themed-styles",
 68:           "componentVersion": "0.1.2",
 69:           "isDirectDependency": false
 70:         },
 71:         {
 72:           "componentId": "c07208f0-ea3b-4c1a-9965-ac1b825211a6",
 73:           "componentName": "@microsoft/sp-http",
 74:           "componentVersion": "1.12.1",
 75:           "isDirectDependency": false
 76:         },
 77:         {
 78:           "componentId": "974a7777-0990-4136-8fa6-95d80114c2e0",
 79:           "componentName": "@microsoft/sp-webpart-base",
 80:           "componentVersion": "1.12.1",
 81:           "isDirectDependency": true
 82:         },
 83:         {
 84:           "componentId": "467dc675-7cc5-4709-8aac-78e3b71bd2f6",
 85:           "componentName": "@microsoft/sp-component-base",
 86:           "componentVersion": "1.12.1",
 87:           "isDirectDependency": false
 88:         },
 89:         {
 90:           "componentId": "0d910c1c-13b9-4e1c-9aa4-b008c5e42d7d",
 91:           "componentName": "react",
 92:           "componentVersion": "16.9.0",
 93:           "isDirectDependency": false
 94:         },
 95:         {
 96:           "componentId": "0d910c1c-13b9-4e1c-9aa4-b008c5e42d7d",
 97:           "componentName": "react",
 98:           "componentVersion": "16.8.5",
 99:           "isDirectDependency": true
100:         },
101:         {
102:           "componentId": "aa0a46ec-1505-43cd-a44a-93f3a5aa460a",
103:           "componentName": "react-dom",
104:           "componentVersion": "16.9.0",
105:           "isDirectDependency": false
106:         },
107:         {
108:           "componentId": "aa0a46ec-1505-43cd-a44a-93f3a5aa460a",
109:           "componentName": "react-dom",
110:           "componentVersion": "16.8.5",
111:           "isDirectDependency": true
112:         }
113:       ]
114:     }
115:   }
116: }
````

## File: components/guides/component-dependency-audit/SharePoint-News-Webpart.json
````json
  1: {
  2:   "bundles": {
  3:     "share-point-news-webpart-web-part": {
  4:       "dependencies": [
  5:         {
  6:           "componentId": "f9e737b7-f0df-4597-ba8c-3060f82380db",
  7:           "componentName": "@microsoft/sp-property-pane",
  8:           "componentVersion": "1.12.1",
  9:           "isDirectDependency": true
 10:         },
 11:         {
 12:           "componentId": "1c6c9123-7aac-41f3-a376-3caea41ed83f",
 13:           "componentName": "@microsoft/sp-loader",
 14:           "componentVersion": "1.12.1",
 15:           "isDirectDependency": false
 16:         },
 17:         {
 18:           "componentId": "8217e442-8ed3-41fd-957d-b112e841286a",
 19:           "componentName": "@ms/sp-telemetry",
 20:           "componentVersion": "0.19.2",
 21:           "isDirectDependency": false
 22:         },
 23:         {
 24:           "componentId": "e40f8203-b39d-425a-a957-714852e33b79",
 25:           "componentName": "@microsoft/sp-dynamic-data",
 26:           "componentVersion": "1.12.1",
 27:           "isDirectDependency": false
 28:         },
 29:         {
 30:           "componentId": "73e1dc6c-8441-42cc-ad47-4bd3659f8a3a",
 31:           "componentName": "@microsoft/sp-lodash-subset",
 32:           "componentVersion": "1.12.1",
 33:           "isDirectDependency": false
 34:         },
 35:         {
 36:           "componentId": "7263c7d0-1d6a-45ec-8d85-d4d1d234171b",
 37:           "componentName": "@microsoft/sp-core-library",
 38:           "componentVersion": "1.12.1",
 39:           "isDirectDependency": false
 40:         },
 41:         {
 42:           "componentId": "01c4df03-e775-48cb-aa14-171ee5199a15",
 43:           "componentName": "tslib",
 44:           "componentVersion": "1.10.0",
 45:           "isDirectDependency": false
 46:         },
 47:         {
 48:           "componentId": "2e09fb9b-13bb-48f2-859f-97d6fff71176",
 49:           "componentName": "@ms/odsp-core-bundle",
 50:           "componentVersion": "1.1.13",
 51:           "isDirectDependency": false
 52:         },
 53:         {
 54:           "componentId": "78359e4b-07c2-43c6-8d0b-d060b4d577e8",
 55:           "componentName": "@microsoft/sp-diagnostics",
 56:           "componentVersion": "1.12.1",
 57:           "isDirectDependency": false
 58:         },
 59:         {
 60:           "componentId": "1c4541f7-5c31-41aa-9fa8-fbc9dc14c0a8",
 61:           "componentName": "@microsoft/sp-page-context",
 62:           "componentVersion": "1.12.1",
 63:           "isDirectDependency": false
 64:         },
 65:         {
 66:           "componentId": "229b8d08-79f3-438b-8c21-4613fc877abd",
 67:           "componentName": "@microsoft/load-themed-styles",
 68:           "componentVersion": "0.1.2",
 69:           "isDirectDependency": false
 70:         },
 71:         {
 72:           "componentId": "c07208f0-ea3b-4c1a-9965-ac1b825211a6",
 73:           "componentName": "@microsoft/sp-http",
 74:           "componentVersion": "1.12.1",
 75:           "isDirectDependency": false
 76:         },
 77:         {
 78:           "componentId": "974a7777-0990-4136-8fa6-95d80114c2e0",
 79:           "componentName": "@microsoft/sp-webpart-base",
 80:           "componentVersion": "1.12.1",
 81:           "isDirectDependency": true
 82:         },
 83:         {
 84:           "componentId": "467dc675-7cc5-4709-8aac-78e3b71bd2f6",
 85:           "componentName": "@microsoft/sp-component-base",
 86:           "componentVersion": "1.12.1",
 87:           "isDirectDependency": false
 88:         },
 89:         {
 90:           "componentId": "0d910c1c-13b9-4e1c-9aa4-b008c5e42d7d",
 91:           "componentName": "react",
 92:           "componentVersion": "16.9.0",
 93:           "isDirectDependency": false
 94:         },
 95:         {
 96:           "componentId": "0d910c1c-13b9-4e1c-9aa4-b008c5e42d7d",
 97:           "componentName": "react",
 98:           "componentVersion": "16.8.5",
 99:           "isDirectDependency": true
100:         },
101:         {
102:           "componentId": "aa0a46ec-1505-43cd-a44a-93f3a5aa460a",
103:           "componentName": "react-dom",
104:           "componentVersion": "16.9.0",
105:           "isDirectDependency": false
106:         },
107:         {
108:           "componentId": "aa0a46ec-1505-43cd-a44a-93f3a5aa460a",
109:           "componentName": "react-dom",
110:           "componentVersion": "16.8.5",
111:           "isDirectDependency": true
112:         }
113:       ]
114:     }
115:   }
116: }
````

## File: components/guides/core-components/GUIDE.md
````markdown
  1: ---
  2: name: core-components
  3: description: "Core component library and design system patterns. Use when building UI, using design tokens, or working with the component library."
  4: risk: unknown
  5: source: community
  6: additional_source: community_canonical
  7: additional_source_license: not_declared_upstream
  8: date_added: "2026-02-27"
  9: ---
 10: 
 11: # Core Components
 12: 
 13: ## Design System Overview
 14: 
 15: Use components from your core library instead of raw platform components. This ensures consistent styling and behavior.
 16: 
 17: ## Design Tokens
 18: 
 19: **NEVER hard-code values. Always use design tokens.**
 20: 
 21: ### Spacing Tokens
 22: 
 23: ```tsx
 24: // CORRECT - Use tokens
 25: <Box padding="$4" marginBottom="$2" />
 26: 
 27: // WRONG - Hard-coded values
 28: <Box padding={16} marginBottom={8} />
 29: ```
 30: 
 31: | Token | Value |
 32: |-------|-------|
 33: | `$1` | 4px |
 34: | `$2` | 8px |
 35: | `$3` | 12px |
 36: | `$4` | 16px |
 37: | `$6` | 24px |
 38: | `$8` | 32px |
 39: 
 40: ### Color Tokens
 41: 
 42: ```tsx
 43: // CORRECT - Semantic tokens
 44: <Text color="$textPrimary" />
 45: <Box backgroundColor="$backgroundSecondary" />
 46: 
 47: // WRONG - Hard-coded colors
 48: <Text color="#333333" />
 49: <Box backgroundColor="rgb(245, 245, 245)" />
 50: ```
 51: 
 52: | Semantic Token | Use For |
 53: |----------------|---------|
 54: | `$textPrimary` | Main text |
 55: | `$textSecondary` | Supporting text |
 56: | `$textTertiary` | Disabled/hint text |
 57: | `$primary500` | Brand/accent color |
 58: | `$statusError` | Error states |
 59: | `$statusSuccess` | Success states |
 60: 
 61: ### Typography Tokens
 62: 
 63: ```tsx
 64: <Text fontSize="$lg" fontWeight="$semibold" />
 65: ```
 66: 
 67: | Token | Size |
 68: |-------|------|
 69: | `$xs` | 12px |
 70: | `$sm` | 14px |
 71: | `$md` | 16px |
 72: | `$lg` | 18px |
 73: | `$xl` | 20px |
 74: | `$2xl` | 24px |
 75: 
 76: ## Core Components
 77: 
 78: ### Box
 79: 
 80: Base layout component with token support:
 81: 
 82: ```tsx
 83: <Box
 84:   padding="$4"
 85:   backgroundColor="$backgroundPrimary"
 86:   borderRadius="$lg"
 87: >
 88:   {children}
 89: </Box>
 90: ```
 91: 
 92: ### HStack / VStack
 93: 
 94: Horizontal and vertical flex layouts:
 95: 
 96: ```tsx
 97: <HStack gap="$3" alignItems="center">
 98:   <Icon name="user" />
 99:   <Text>Username</Text>
100: </HStack>
101: 
102: <VStack gap="$4" padding="$4">
103:   <Heading>Title</Heading>
104:   <Text>Content</Text>
105: </VStack>
106: ```
107: 
108: ### Text
109: 
110: Typography with token support:
111: 
112: ```tsx
113: <Text
114:   fontSize="$lg"
115:   fontWeight="$semibold"
116:   color="$textPrimary"
117: >
118:   Hello World
119: </Text>
120: ```
121: 
122: ### Button
123: 
124: Interactive button with variants:
125: 
126: ```tsx
127: <Button
128:   onPress={handlePress}
129:   variant="solid"
130:   size="md"
131:   isLoading={loading}
132:   isDisabled={disabled}
133: >
134:   Click Me
135: </Button>
136: ```
137: 
138: | Variant | Use For |
139: |---------|---------|
140: | `solid` | Primary actions |
141: | `outline` | Secondary actions |
142: | `ghost` | Tertiary/subtle actions |
143: | `link` | Inline actions |
144: 
145: ### Input
146: 
147: Form input with validation:
148: 
149: ```tsx
150: <Input
151:   value={value}
152:   onChangeText={setValue}
153:   placeholder="Enter text"
154:   error={touched ? errors.field : undefined}
155:   label="Field Name"
156: />
157: ```
158: 
159: ### Card
160: 
161: Content container:
162: 
163: ```tsx
164: <Card padding="$4" gap="$3">
165:   <CardHeader>
166:     <Heading size="sm">Card Title</Heading>
167:   </CardHeader>
168:   <CardBody>
169:     <Text>Card content</Text>
170:   </CardBody>
171: </Card>
172: ```
173: 
174: ## Layout Patterns
175: 
176: ### Screen Layout
177: 
178: ```tsx
179: const MyScreen = () => (
180:   <Screen>
181:     <ScreenHeader title="Page Title" />
182:     <ScreenContent padding="$4">
183:       {/* Content */}
184:     </ScreenContent>
185:   </Screen>
186: );
187: ```
188: 
189: ### Form Layout
190: 
191: ```tsx
192: <VStack gap="$4" padding="$4">
193:   <Input label="Name" {...nameProps} />
194:   <Input label="Email" {...emailProps} />
195:   <Button isLoading={loading}>Submit</Button>
196: </VStack>
197: ```
198: 
199: ### List Item Layout
200: 
201: ```tsx
202: <HStack
203:   padding="$4"
204:   gap="$3"
205:   alignItems="center"
206:   borderBottomWidth={1}
207:   borderColor="$borderLight"
208: >
209:   <Avatar source={{ uri: imageUrl }} size="md" />
210:   <VStack flex={1}>
211:     <Text fontWeight="$semibold">{title}</Text>
212:     <Text color="$textSecondary" fontSize="$sm">{subtitle}</Text>
213:   </VStack>
214:   <Icon name="chevron-right" color="$textTertiary" />
215: </HStack>
216: ```
217: 
218: ## Anti-Patterns
219: 
220: ```tsx
221: // WRONG - Hard-coded values
222: <View style={{ padding: 16, backgroundColor: '#fff' }}>
223: 
224: // CORRECT - Design tokens
225: <Box padding="$4" backgroundColor="$backgroundPrimary">
226: 
227: 
228: // WRONG - Raw platform components
229: import { View, Text } from 'react-native';
230: 
231: // CORRECT - Core components
232: import { Box, Text } from 'components/core';
233: 
234: 
235: // WRONG - Inline styles
236: <Text style={{ fontSize: 18, fontWeight: '600' }}>
237: 
238: // CORRECT - Token props
239: <Text fontSize="$lg" fontWeight="$semibold">
240: ```
241: 
242: ## Component Props Pattern
243: 
244: When creating components, use token-based props:
245: 
246: ```tsx
247: interface CardProps {
248:   padding?: '$2' | '$4' | '$6';
249:   variant?: 'elevated' | 'outlined' | 'filled';
250:   children: React.ReactNode;
251: }
252: 
253: const Card = ({ padding = '$4', variant = 'elevated', children }: CardProps) => (
254:   <Box
255:     padding={padding}
256:     backgroundColor="$backgroundPrimary"
257:     borderRadius="$lg"
258:     {...variantStyles[variant]}
259:   >
260:     {children}
261:   </Box>
262: );
263: ```
264: 
265: ## Integration with Other Skills
266: 
267: - **react-ui-patterns**: Use core components for UI states
268: - **testing-patterns**: Mock core components in tests
269: - **storybook**: Document component variants
270: 
271: ## When to Use
272: Use this guide when building UI, using design tokens, working with the core component library, or producing component showcases.
273: 
274: ## Limitations
275: - Use this skill only when the task clearly matches the scope described above.
276: - Do not treat the output as a substitute for environment-specific validation, testing, or expert review.
277: - Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.
278: 
279: ### Additional showcase limitations
280: - Use this skill only when the task clearly matches its upstream source and local project context.
281: - Verify commands, generated code, dependencies, credentials, and external service behavior before applying changes.
282: - Do not treat examples as a substitute for environment-specific tests, security review, or user approval for destructive or costly actions.
````

## File: components/guides/ui-component/GUIDE.md
````markdown
 1: ---
 2: name: ui-component
 3: description: Generate a new UI component following the StyleSeed design conventions
 4: risk: unknown
 5: source: https://github.com/bitjaru/styleseed/tree/main/engine/.claude/skills/ss-component
 6: source_repo: bitjaru/styleseed
 7: source_type: community
 8: date_added: 2026-07-01
 9: license: MIT
10: license_source: https://github.com/bitjaru/styleseed/blob/main/LICENSE
11: ---
12: 
13: # UI Component Generator
14: ## When to Use
15: 
16: Use this skill when you need generate a new UI component following the StyleSeed design conventions.
17: 
18: 
19: ## When NOT to use
20: 
21: - For full-page scaffolding → use `/ss-page`
22: - For composed multi-component patterns → use `/ss-pattern`
23: - For tweaking an existing component — just edit the file directly
24: - For non-StyleSeed projects (no `components/ui/` directory or no Tailwind v4)
25: 
26: Generate a new component: **$0**
27: Description: $ARGUMENTS
28: 
29: ## Instructions
30: 
31: 1. First, read the design system seed for context:
32:    - Read `CLAUDE.md` for component conventions
33:    - Read `css/theme.css` for available design tokens
34:    - Read `components/ui/button.tsx` as a reference pattern
35: 
36: 2. Follow these conventions strictly:
37:    - Use `function` declaration (not `const`)
38:    - Add `data-slot="component-name"` attribute
39:    - Use `cn()` from `@/components/ui/utils` for all className merging
40:    - Use `React.ComponentProps<>` for prop typing
41:    - Always support `className` prop for overrides
42:    - Use CVA (`class-variance-authority`) if the component has variants
43:    - Use semantic color tokens (`bg-card`, `text-foreground`) — never inline hex
44: 
45: 3. Design token usage:
46:    - Colors: `text-foreground`, `bg-card`, `text-brand`, `text-muted-foreground`, `border-border`
47:    - Shadows: `shadow-[var(--shadow-card)]`, `shadow-[var(--shadow-elevated)]`
48:    - Radius: `rounded-md`, `rounded-lg`, `rounded-2xl`
49:    - Spacing: multiples of 6px (`p-1.5`, `p-3`, `p-6`)
50:    - Motion: `duration-[var(--duration-fast)]`, `ease-[var(--ease-default)]`
51: 
52: 4. Typography rules:
53:    - Display (36-48px): `leading-none tracking-[-0.02em]`
54:    - Heading (18-24px): `leading-snug tracking-[-0.01em]`
55:    - Body (14-17px): `leading-normal` (default tracking)
56:    - Caption uppercase (10-13px): `tracking-[0.05em]`
57:    - Use `size-*` shorthand instead of `w-* h-*`
58:    - Use `ms-*/me-*` instead of `ml-*/mr-*` (logical properties)
59: 
60: 5. Accessibility requirements:
61:    - Minimum touch target: 44x44px (`min-h-11 min-w-11`)
62:    - Support `aria-*` attributes passthrough
63:    - Use `focus-visible:ring-2 focus-visible:ring-ring` for keyboard focus
64:    - Respect `prefers-reduced-motion` for animations
65: 
66: 6. Export the component as a named export (not default)
67: 
68: 7. Place the file in the appropriate directory:
69:    - Primitive/reusable → `src/components/ui/`
70:    - Composed pattern → `src/components/patterns/`
71: 
72: ## Limitations
73: 
74: - Use this skill only when the task clearly matches its upstream source and local project context.
75: - Verify commands, generated code, dependencies, credentials, and external service behavior before applying changes.
76: - Do not treat examples as a substitute for environment-specific tests, security review, or user approval for destructive or costly actions.
````

## File: components/references/architecture-and-examples.md
````markdown
 1: # Architecture and source examples
 2: 
 3: ## Choose a composition model
 4: 
 5: | Need | Pattern |
 6: | --- | --- |
 7: | A few named visual or semantic options | Typed variants with stable defaults. Reuse CVA when the library already uses it |
 8: | Coordinated parts such as tabs or a dialog | Compound components with narrowly scoped shared state and explicit part contracts |
 9: | Reusable interaction with different markup | Existing accessible headless primitive or a focused hook with documented ownership |
10: | A specific region callers need to customize | Named slot or typed render prop when the customization depends on internal state |
11: | The same behavior on an alternate semantic element | Existing polymorphic or as-child API with verified refs, event composition, and valid attributes |
12: | Layout that changes with available space | CSS media or container queries using the project's layout tokens |
13: 
14: Keep shared style variants separate from semantic state. Use documented state or slot attributes when CSS needs them and preserve their contract. For an as-child trigger, verify the child accepts forwarded props and a ref, and verify that prevented events and disabled behavior survive composition.
15: 
16: ## Adapt to the actual design system
17: 
18: - Reuse core layout and typography primitives such as Box, Stack, Text, and Card when the host library already exposes them. Use its spacing, color, and typography scale for screen, form, and list compositions. Confirm event and input prop names in the local library before using APIs such as `onPress` or `onChangeText`.
19: - In a StyleSeed project, inspect its conventions, theme CSS, and current primitive before modeling the new component. Preserve its named exports, `data-slot` identifiers, supported class merge helper, and semantic token classes. Reuse its variant and typography conventions only where the project defines them. The archive's StyleSeed guidance and bundled TSX examples use different helper paths.
20: - Record each candidate primitive's package, peer dependencies, local helpers, global CSS or tokens, provider requirements, and rendering environment. Confirm a copied API works with the host's pinned versions, then verify actual consumers before replacing an established primitive.
21: 
22: ## Bundled source examples
23: 
24: The original TSX references are in [examples/ui](../examples/ui). Use them for targeted inspection after reviewing the host component and dependencies.
25: 
26: | Category | Start with |
27: | --- | --- |
28: | Variants and slots | [Button](../examples/ui/button.tsx), [Badge](../examples/ui/badge.tsx), [Toggle group](../examples/ui/toggle-group.tsx) |
29: | Forms and inputs | [Form](../examples/ui/form.tsx), [Select](../examples/ui/select.tsx), [Calendar](../examples/ui/calendar.tsx) |
30: | Overlays and feedback | [Dialog](../examples/ui/dialog.tsx), [Drawer](../examples/ui/drawer.tsx), [Toaster](../examples/ui/toaster.tsx), [Sonner](../examples/ui/sonner.tsx) |
31: | Layout and navigation | [Card](../examples/ui/card.tsx), [Tabs](../examples/ui/tabs.tsx), [Carousel](../examples/ui/carousel.tsx), [Resizable](../examples/ui/resizable.tsx) |
32: 
33: The archive supplies example source files. It assumes local dependencies such as `@/lib/utils` and `@/hooks/use-toast`, theme classes, and packages including Radix UI, CVA, Lucide, React Hook Form, and specialized controls. Match those dependencies to the project before adapting examples. Check keyboard paths, naming, focus, refs, form semantics, and responsive behavior after adaptation.
````

## File: components/references/distribution.md
````markdown
1: # Distribution
2: 
3: - Identify the actual consumer route: source import, workspace package, package registry, or design-tool integration. Reuse the package's entry points and manifest conventions. Expose only intended components, types, styles, and stable composition points.
4: - Verify built artifacts and types against a real consumer entry point when possible. Check required peer dependencies, assets and CSS inclusion, any applicable module formats, and server/client boundaries. For generated manifests or registries, use the established generator and check the resulting consumer import.
5: - For migrations, find usages and compare variants, defaults, event payloads and order, refs, CSS hooks, and accessible behavior. Map legacy props to the new surface and preserve existing behavior until migration is explicitly in scope. Retain a compatibility path when callers still depend on it.
6: - For Webflow or another host integration, follow its adapter conventions and verify host-facing properties and rendered behavior in the actual host where available. Account for differences in style isolation and provider availability.
````

## File: components/references/implementation.md
````markdown
 1: # Implementation and accessibility
 2: 
 3: - Prefer native elements for actions, links, and form inputs. Preserve browser behavior, including form submission, cancellation, and disabled semantics. Name icon-only controls and associate descriptions and errors with their inputs. Support keyboard and pointer interactions without depending on hover.
 4: - Reuse the app's accessible primitive for complex interactions where possible. Match its keyboard model and focus movement to the pattern. Verify default focus, escape behavior, focus restoration, scroll behavior, and disabled items as applicable. Apply live announcements to meaningful status changes and respect reduced-motion preferences.
 5: - Set clear ownership for controlled state and callbacks. Keep initial defaults distinct from actively controlled values. Define reset, pending, and display behavior and preserve caller callback ordering. Keep ephemeral state close to the component and use feature-owned state when multiple steps coordinate.
 6: - Use typed slots or children for meaningful composition. Keep event handlers, ref wiring, styling attributes, and accessibility props intact when composing primitives or forwarding to another element. Use the repo's existing polymorphic or as-child contract when changing element semantics.
 7: - Use semantic CSS variables or the project's token utilities and layer caller overrides in the established order. Expose documented data attributes when CSS or tooling needs actual component state. Check responsive sizing and overflow at the component's real container widths.
 8: - Preserve existing import paths, DOM semantics, defaults, and public behavior during refactors. Verify SSR-safe IDs and initial markup where components render on the server.
 9: 
10: Use the pattern-specific keyboard and semantic guidance in the [ARIA Authoring Practices Guide](https://www.w3.org/WAI/ARIA/apg/patterns/), then verify the rendered component in the browser.
````

## File: components/references/specification.md
````markdown
 1: # Specification and design
 2: 
 3: Start from the smallest reusable unit with a clear purpose. Keep page or flow orchestration with its feature unless other consumers need the same behavior.
 4: 
 5: | Spec item | Record |
 6: | --- | --- |
 7: | Purpose | User action or information, placement, existing component to reuse |
 8: | Anatomy | Required and optional parts, slots, ordering, and text or icon constraints |
 9: | API | Prop or slot, type, default, ownership, and effect on behavior |
10: | Variants | Differences in meaning, density, or layout and supported combinations |
11: | State | Trigger, visible result, available actions, and focus or announcement behavior |
12: | Layout | Intrinsic sizing, wrapping, truncation, overflow, and responsiveness |
13: | Tokens | Semantic roles for surface, text, borders, interaction, motion, and typography |
14: | Compatibility | Existing imports, defaults, emitted events, styles, and migration implications |
15: 
16: Specify only applicable states, such as hover, focus-visible, selected, expanded, pending, disabled, empty, or error. Test high-risk intersections like disabled plus selected, long labels at a narrow width, or pending with validation feedback. Use minimum examples that demonstrate their different behaviors.
17: 
18: For a Figma handoff, inspect the specified nodes, variant axes, variables, layout rules, and interactions. Map each material difference to a prop, slot, token, or responsive rule. Read design and code together to identify missing focus, error, or overflow behavior. Record consequential design assumptions. Use the design system's existing font, color, spacing, and motion tokens. Add a token only when the semantic role needs one.
````

## File: components/references/verification.md
````markdown
1: # Storybook and quality checks
2: 
3: 1. Use the existing Storybook version and repository conventions for story metadata, args, controls, provider decorators, and module imports. Supply real context wrappers when needed. Use deterministic fixture data and predictable async behavior.
4: 2. Add or update stories for the public defaults, meaningful variants and states, and one realistic composition when it proves integration. Show controlled usage when it is part of the public API. Keep story args aligned with supported props. Include a constrained viewport or container for layout-sensitive components.
5: 3. Use interaction tests where behavior needs verification. Drive actions through accessible roles and names and assert the visible result, callback, keyboard operation, or focus recovery. Include failure or pending cases where async behavior is consequential. Reuse existing automation and visual comparison tooling.
6: 4. Review real rendering across relevant widths and themes. Check focus visibility, long content, icon alignment, contrast, clipping, overflow, and layout changes. Automated accessibility checks can supplement manual keyboard and screen-reader checks.
7: 5. Run existing typecheck, lint, tests, and Storybook build as applicable. Verify the component in the product when app-level providers, routing, form submission, CSS, or responsive containers can change the outcome. Keep screenshots or source design links available when visual fidelity needs review.
8: 
9: See the installed version's [Storybook documentation](https://storybook.js.org/docs) for story and test APIs.
````

## File: components/README.md
````markdown
1: # Components master skill
2: 
3: This archive contains one skill, `components`, with its entry point at `components/SKILL.md`. Extract or install the skill folder using your host's supported skill installation mechanism. Internal `GUIDE.md` documents are routed by the master and are not separate installable skills.
4: 
5: The five guides cover component architecture, building components, StyleSeed UI components, core components and showcases, and component dependency auditing. Shared references live in `references/`, topic references in `guides/building-components/references/`, and 43 source examples in `examples/ui/`. The examples are not a standalone installable library; adapt them to the host project.
````

## File: components/SKILL.md
````markdown
 1: ---
 2: name: "components"
 3: description: >-
 4:   For designing, building, auditing, documenting, and distributing accessible reusable UI components, component libraries, design-system primitives, and React/Tailwind UI implementations. Select the appropriate internal guide and examples for the task. Skills include specify, design, implement, review, document, and release reusable UI components and design-system primitives. Use for component anatomy, variants and states, Figma-to-code handoff, tokens and themes, accessible interactions, typed props and slots, compound and headless components, primitive dependency audits, Storybook stories and interaction tests, responsive visual QA, package or registry exports, and component migrations.
 5: ---
 6: # Components
 7: 
 8: Use this **single skill entry point** for all component-design and component-engineering work. The linked guides are internal reference documents, **not independently installable skills**. Read only the guides needed for the user's task, then consult their referenced source files.
 9: 
10: ## Routing table
11: 
12: | User request / intent | Internal guide | Scope |
13: | --- | --- | --- |
14: | Architecture, compound components, component APIs, composition, testing patterns | [Component architecture](guides/component-architecture/GUIDE.md) | Architectural patterns and examples |
15: | Build accessible, composable primitives or publish a reusable component library | [Building components](guides/building-components/GUIDE.md) | Reference hub for accessibility, polymorphism, tokens, distribution, and docs |
16: | Generate a new component in an existing StyleSeed/Tailwind v4 project | [UI component](guides/ui-component/GUIDE.md) | Project-specific conventions; apply **only** if its prerequisites hold |
17: | Work with core library, semantic tokens, layout, common component APIs, or showcases | [Core components](guides/core-components/GUIDE.md) | Design-system patterns (platform-specific examples) |
18: | Audit component dependencies, shared primitives, version divergence, or migration impact | [Component dependency audit](guides/component-dependency-audit/GUIDE.md) | Dependency inventory, impact analysis, and SPFx examples |
19: | Examine existing UI component implementations | [UI examples](examples/ui/) | Source examples; adapt to project's dependencies |
20: 
21: 
22: ## Execution workflow
23: 
24: 1. Determine whether the work is architecture, construction, audit, documentation, showcase, or distribution; choose relevant guides from the table.
25: 2. Inspect the actual project's framework, versions, tokens, components, imports, accessibility conventions, and test setup before applying any guide's examples. Trace the normal product entry point for an existing component.
26: 3. Prefer existing project components and design tokens over inventing parallel primitives. Treat StyleSeed, React Native-like token APIs, and shadcn/Radix-style examples as distinct conventions, not universal defaults.
27: 4. For new or modified components, define the accessible interaction model, controlled/uncontrolled API, typing, state, keyboard/focus behavior, styling, variants, and integration boundaries.
28: 5. Establish the component contract. Describe required anatomy, states, interactions, responsive behavior, accessibility, and compatibility. Map design variants to meaningful props or slots. Resolve mismatches between design and implemented behavior using the task and repository conventions.
29: 6. Implement with the existing primitive and semantic tokens where possible. Keep state ownership explicit, preserve native semantics and caller behavior, and expose focused composition points. Inspect the rendered result at representative sizes and themes.
30: 7. Validate with the project's formatter, type checker, tests, story/preview system, and accessibility checks when available. Do not claim tests ran unless they did.
31: 8. Document and verify the requested surface. When the project uses Storybook, use its existing story and provider patterns to expose meaningful states. Exercise the normal product path for integration-dependent behavior. Check public imports when packaging changes and report what was verified.
32: 9. For npm/registry publishing or external distribution, consult the distribution references under `guides/building-components/references/`.
33: 
34: 
35: ## Further references
36: 
37: The [Building Components guide](guides/building-components/GUIDE.md) links to its topic-level `.mdx` references, including accessibility, composition, design tokens, state, types, documentation, registry, and npm distribution.
38: The `examples/ui/` folder contains **source examples**, not a ready-to-install standalone library; check local dependencies and aliases before reuse.
39: 
40: 
41: | Task | Reference |
42: | --- | --- |
43: | Component anatomy, spec, variants, tokens, and Figma handoff | [Specification and design](references/specification.md) |
44: | Props, slots, controlled state, semantics, and accessibility | [Implementation and accessibility](references/implementation.md) |
45: | Stories, interaction tests, visual review, and integration QA | [Storybook and quality checks](references/verification.md) |
46: | Compound and headless APIs, polymorphism, CVA, StyleSeed, and bundled React primitives | [Architecture and source examples](references/architecture-and-examples.md) |
47: | Exports, manifests, packaging, and migration | [Distribution](references/distribution.md) |
48: 
49: Use the repository's installed framework and tooling. Use React Master for React app-level concerns and TypeScript Master for advanced type design when available.
````
