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
- Only files matching these patterns are included: visual-composition/**/*
- Files matching these patterns are excluded: *.test.ts, docs/**
- Files matching patterns in .gitignore are excluded
- Files matching default ignore patterns are excluded
- Code comments have been removed from supported file types
- Line numbers have been added to the beginning of each line
- Content has been formatted for parsing in markdown style
- Files are sorted by Git change count (files with more changes are at the bottom)

# Directory Structure
````
visual-composition/
  guides/
    canvas-design/
      canvas-fonts/
        ArsenalSC-OFL.txt
        BigShoulders-OFL.txt
        Boldonse-OFL.txt
        BricolageGrotesque-OFL.txt
        CrimsonPro-OFL.txt
        DMMono-OFL.txt
        EricaOne-OFL.txt
        GeistMono-OFL.txt
        Gloock-OFL.txt
        IBMPlexMono-OFL.txt
        InstrumentSans-OFL.txt
        Italiana-OFL.txt
        JetBrainsMono-OFL.txt
        Jura-OFL.txt
        LibreBaskerville-OFL.txt
        Lora-OFL.txt
        NationalPark-OFL.txt
        NothingYouCouldDo-OFL.txt
        Outfit-OFL.txt
        PixelifySans-OFL.txt
        PoiretOne-OFL.txt
        README.md
        RedHatMono-OFL.txt
        Silkscreen-OFL.txt
        SmoochSans-OFL.txt
        Tektur-OFL.txt
        WorkSans-OFL.txt
        YoungSerif-OFL.txt
      GUIDE.md
    design-spatial/
      scripts/
        layout-audit.js
      GUIDE.md
    gestalt-laws/
      GUIDE.md
    high-end-visual-design/
      GUIDE.md
    layout-components/
      GUIDE.md
    readable-measure/
      GUIDE.md
    spacing-system/
      GUIDE.md
    ui-visual-validator/
      GUIDE.md
    user-interface-designer/
      GUIDE.md
    visual-content/
      GUIDE.md
    visual-design-foundations/
      GUIDE.md
    visual-hierarchy/
      GUIDE.md
    von-restorff-effect/
      GUIDE.md
  LICENSE.txt
  README.md
  SKILL.md
````

# Files

## File: visual-composition/guides/canvas-design/canvas-fonts/ArsenalSC-OFL.txt
````
 1: Copyright 2012 The Arsenal Project Authors (andrij.design@gmail.com)
 2: 
 3: This Font Software is licensed under the SIL Open Font License, Version 1.1.
 4: This license is copied below, and is also available with a FAQ at:
 5: https://openfontlicense.org
 6: 
 7: 
 8: -----------------------------------------------------------
 9: SIL OPEN FONT LICENSE Version 1.1 - 26 February 2007
10: -----------------------------------------------------------
11: 
12: PREAMBLE
13: The goals of the Open Font License (OFL) are to stimulate worldwide
14: development of collaborative font projects, to support the font creation
15: efforts of academic and linguistic communities, and to provide a free and
16: open framework in which fonts may be shared and improved in partnership
17: with others.
18: 
19: The OFL allows the licensed fonts to be used, studied, modified and
20: redistributed freely as long as they are not sold by themselves. The
21: fonts, including any derivative works, can be bundled, embedded, 
22: redistributed and/or sold with any software provided that any reserved
23: names are not used by derivative works. The fonts and derivatives,
24: however, cannot be released under any other type of license. The
25: requirement for fonts to remain under this license does not apply
26: to any document created using the fonts or their derivatives.
27: 
28: DEFINITIONS
29: "Font Software" refers to the set of files released by the Copyright
30: Holder(s) under this license and clearly marked as such. This may
31: include source files, build scripts and documentation.
32: 
33: "Reserved Font Name" refers to any names specified as such after the
34: copyright statement(s).
35: 
36: "Original Version" refers to the collection of Font Software components as
37: distributed by the Copyright Holder(s).
38: 
39: "Modified Version" refers to any derivative made by adding to, deleting,
40: or substituting -- in part or in whole -- any of the components of the
41: Original Version, by changing formats or by porting the Font Software to a
42: new environment.
43: 
44: "Author" refers to any designer, engineer, programmer, technical
45: writer or other person who contributed to the Font Software.
46: 
47: PERMISSION & CONDITIONS
48: Permission is hereby granted, free of charge, to any person obtaining
49: a copy of the Font Software, to use, study, copy, merge, embed, modify,
50: redistribute, and sell modified and unmodified copies of the Font
51: Software, subject to the following conditions:
52: 
53: 1) Neither the Font Software nor any of its individual components,
54: in Original or Modified Versions, may be sold by itself.
55: 
56: 2) Original or Modified Versions of the Font Software may be bundled,
57: redistributed and/or sold with any software, provided that each copy
58: contains the above copyright notice and this license. These can be
59: included either as stand-alone text files, human-readable headers or
60: in the appropriate machine-readable metadata fields within text or
61: binary files as long as those fields can be easily viewed by the user.
62: 
63: 3) No Modified Version of the Font Software may use the Reserved Font
64: Name(s) unless explicit written permission is granted by the corresponding
65: Copyright Holder. This restriction only applies to the primary font name as
66: presented to the users.
67: 
68: 4) The name(s) of the Copyright Holder(s) or the Author(s) of the Font
69: Software shall not be used to promote, endorse or advertise any
70: Modified Version, except to acknowledge the contribution(s) of the
71: Copyright Holder(s) and the Author(s) or with their explicit written
72: permission.
73: 
74: 5) The Font Software, modified or unmodified, in part or in whole,
75: must be distributed entirely under this license, and must not be
76: distributed under any other license. The requirement for fonts to
77: remain under this license does not apply to any document created
78: using the Font Software.
79: 
80: TERMINATION
81: This license becomes null and void if any of the above conditions are
82: not met.
83: 
84: DISCLAIMER
85: THE FONT SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
86: EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO ANY WARRANTIES OF
87: MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT
88: OF COPYRIGHT, PATENT, TRADEMARK, OR OTHER RIGHT. IN NO EVENT SHALL THE
89: COPYRIGHT HOLDER BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY,
90: INCLUDING ANY GENERAL, SPECIAL, INDIRECT, INCIDENTAL, OR CONSEQUENTIAL
91: DAMAGES, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING
92: FROM, OUT OF THE USE OR INABILITY TO USE THE FONT SOFTWARE OR FROM
93: OTHER DEALINGS IN THE FONT SOFTWARE.
````

## File: visual-composition/guides/canvas-design/canvas-fonts/BigShoulders-OFL.txt
````
 1: Copyright 2019 The Big Shoulders Project Authors (https://github.com/xotypeco/big_shoulders)
 2: 
 3: This Font Software is licensed under the SIL Open Font License, Version 1.1.
 4: This license is copied below, and is also available with a FAQ at:
 5: https://openfontlicense.org
 6: 
 7: 
 8: -----------------------------------------------------------
 9: SIL OPEN FONT LICENSE Version 1.1 - 26 February 2007
10: -----------------------------------------------------------
11: 
12: PREAMBLE
13: The goals of the Open Font License (OFL) are to stimulate worldwide
14: development of collaborative font projects, to support the font creation
15: efforts of academic and linguistic communities, and to provide a free and
16: open framework in which fonts may be shared and improved in partnership
17: with others.
18: 
19: The OFL allows the licensed fonts to be used, studied, modified and
20: redistributed freely as long as they are not sold by themselves. The
21: fonts, including any derivative works, can be bundled, embedded, 
22: redistributed and/or sold with any software provided that any reserved
23: names are not used by derivative works. The fonts and derivatives,
24: however, cannot be released under any other type of license. The
25: requirement for fonts to remain under this license does not apply
26: to any document created using the fonts or their derivatives.
27: 
28: DEFINITIONS
29: "Font Software" refers to the set of files released by the Copyright
30: Holder(s) under this license and clearly marked as such. This may
31: include source files, build scripts and documentation.
32: 
33: "Reserved Font Name" refers to any names specified as such after the
34: copyright statement(s).
35: 
36: "Original Version" refers to the collection of Font Software components as
37: distributed by the Copyright Holder(s).
38: 
39: "Modified Version" refers to any derivative made by adding to, deleting,
40: or substituting -- in part or in whole -- any of the components of the
41: Original Version, by changing formats or by porting the Font Software to a
42: new environment.
43: 
44: "Author" refers to any designer, engineer, programmer, technical
45: writer or other person who contributed to the Font Software.
46: 
47: PERMISSION & CONDITIONS
48: Permission is hereby granted, free of charge, to any person obtaining
49: a copy of the Font Software, to use, study, copy, merge, embed, modify,
50: redistribute, and sell modified and unmodified copies of the Font
51: Software, subject to the following conditions:
52: 
53: 1) Neither the Font Software nor any of its individual components,
54: in Original or Modified Versions, may be sold by itself.
55: 
56: 2) Original or Modified Versions of the Font Software may be bundled,
57: redistributed and/or sold with any software, provided that each copy
58: contains the above copyright notice and this license. These can be
59: included either as stand-alone text files, human-readable headers or
60: in the appropriate machine-readable metadata fields within text or
61: binary files as long as those fields can be easily viewed by the user.
62: 
63: 3) No Modified Version of the Font Software may use the Reserved Font
64: Name(s) unless explicit written permission is granted by the corresponding
65: Copyright Holder. This restriction only applies to the primary font name as
66: presented to the users.
67: 
68: 4) The name(s) of the Copyright Holder(s) or the Author(s) of the Font
69: Software shall not be used to promote, endorse or advertise any
70: Modified Version, except to acknowledge the contribution(s) of the
71: Copyright Holder(s) and the Author(s) or with their explicit written
72: permission.
73: 
74: 5) The Font Software, modified or unmodified, in part or in whole,
75: must be distributed entirely under this license, and must not be
76: distributed under any other license. The requirement for fonts to
77: remain under this license does not apply to any document created
78: using the Font Software.
79: 
80: TERMINATION
81: This license becomes null and void if any of the above conditions are
82: not met.
83: 
84: DISCLAIMER
85: THE FONT SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
86: EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO ANY WARRANTIES OF
87: MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT
88: OF COPYRIGHT, PATENT, TRADEMARK, OR OTHER RIGHT. IN NO EVENT SHALL THE
89: COPYRIGHT HOLDER BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY,
90: INCLUDING ANY GENERAL, SPECIAL, INDIRECT, INCIDENTAL, OR CONSEQUENTIAL
91: DAMAGES, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING
92: FROM, OUT OF THE USE OR INABILITY TO USE THE FONT SOFTWARE OR FROM
93: OTHER DEALINGS IN THE FONT SOFTWARE.
````

## File: visual-composition/guides/canvas-design/canvas-fonts/Boldonse-OFL.txt
````
 1: Copyright 2024 The Boldonse Project Authors (https://github.com/googlefonts/boldonse)
 2: 
 3: This Font Software is licensed under the SIL Open Font License, Version 1.1.
 4: This license is copied below, and is also available with a FAQ at:
 5: https://openfontlicense.org
 6: 
 7: 
 8: -----------------------------------------------------------
 9: SIL OPEN FONT LICENSE Version 1.1 - 26 February 2007
10: -----------------------------------------------------------
11: 
12: PREAMBLE
13: The goals of the Open Font License (OFL) are to stimulate worldwide
14: development of collaborative font projects, to support the font creation
15: efforts of academic and linguistic communities, and to provide a free and
16: open framework in which fonts may be shared and improved in partnership
17: with others.
18: 
19: The OFL allows the licensed fonts to be used, studied, modified and
20: redistributed freely as long as they are not sold by themselves. The
21: fonts, including any derivative works, can be bundled, embedded, 
22: redistributed and/or sold with any software provided that any reserved
23: names are not used by derivative works. The fonts and derivatives,
24: however, cannot be released under any other type of license. The
25: requirement for fonts to remain under this license does not apply
26: to any document created using the fonts or their derivatives.
27: 
28: DEFINITIONS
29: "Font Software" refers to the set of files released by the Copyright
30: Holder(s) under this license and clearly marked as such. This may
31: include source files, build scripts and documentation.
32: 
33: "Reserved Font Name" refers to any names specified as such after the
34: copyright statement(s).
35: 
36: "Original Version" refers to the collection of Font Software components as
37: distributed by the Copyright Holder(s).
38: 
39: "Modified Version" refers to any derivative made by adding to, deleting,
40: or substituting -- in part or in whole -- any of the components of the
41: Original Version, by changing formats or by porting the Font Software to a
42: new environment.
43: 
44: "Author" refers to any designer, engineer, programmer, technical
45: writer or other person who contributed to the Font Software.
46: 
47: PERMISSION & CONDITIONS
48: Permission is hereby granted, free of charge, to any person obtaining
49: a copy of the Font Software, to use, study, copy, merge, embed, modify,
50: redistribute, and sell modified and unmodified copies of the Font
51: Software, subject to the following conditions:
52: 
53: 1) Neither the Font Software nor any of its individual components,
54: in Original or Modified Versions, may be sold by itself.
55: 
56: 2) Original or Modified Versions of the Font Software may be bundled,
57: redistributed and/or sold with any software, provided that each copy
58: contains the above copyright notice and this license. These can be
59: included either as stand-alone text files, human-readable headers or
60: in the appropriate machine-readable metadata fields within text or
61: binary files as long as those fields can be easily viewed by the user.
62: 
63: 3) No Modified Version of the Font Software may use the Reserved Font
64: Name(s) unless explicit written permission is granted by the corresponding
65: Copyright Holder. This restriction only applies to the primary font name as
66: presented to the users.
67: 
68: 4) The name(s) of the Copyright Holder(s) or the Author(s) of the Font
69: Software shall not be used to promote, endorse or advertise any
70: Modified Version, except to acknowledge the contribution(s) of the
71: Copyright Holder(s) and the Author(s) or with their explicit written
72: permission.
73: 
74: 5) The Font Software, modified or unmodified, in part or in whole,
75: must be distributed entirely under this license, and must not be
76: distributed under any other license. The requirement for fonts to
77: remain under this license does not apply to any document created
78: using the Font Software.
79: 
80: TERMINATION
81: This license becomes null and void if any of the above conditions are
82: not met.
83: 
84: DISCLAIMER
85: THE FONT SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
86: EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO ANY WARRANTIES OF
87: MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT
88: OF COPYRIGHT, PATENT, TRADEMARK, OR OTHER RIGHT. IN NO EVENT SHALL THE
89: COPYRIGHT HOLDER BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY,
90: INCLUDING ANY GENERAL, SPECIAL, INDIRECT, INCIDENTAL, OR CONSEQUENTIAL
91: DAMAGES, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING
92: FROM, OUT OF THE USE OR INABILITY TO USE THE FONT SOFTWARE OR FROM
93: OTHER DEALINGS IN THE FONT SOFTWARE.
````

## File: visual-composition/guides/canvas-design/canvas-fonts/BricolageGrotesque-OFL.txt
````
 1: Copyright 2022 The Bricolage Grotesque Project Authors (https://github.com/ateliertriay/bricolage)
 2: 
 3: This Font Software is licensed under the SIL Open Font License, Version 1.1.
 4: This license is copied below, and is also available with a FAQ at:
 5: https://openfontlicense.org
 6: 
 7: 
 8: -----------------------------------------------------------
 9: SIL OPEN FONT LICENSE Version 1.1 - 26 February 2007
10: -----------------------------------------------------------
11: 
12: PREAMBLE
13: The goals of the Open Font License (OFL) are to stimulate worldwide
14: development of collaborative font projects, to support the font creation
15: efforts of academic and linguistic communities, and to provide a free and
16: open framework in which fonts may be shared and improved in partnership
17: with others.
18: 
19: The OFL allows the licensed fonts to be used, studied, modified and
20: redistributed freely as long as they are not sold by themselves. The
21: fonts, including any derivative works, can be bundled, embedded, 
22: redistributed and/or sold with any software provided that any reserved
23: names are not used by derivative works. The fonts and derivatives,
24: however, cannot be released under any other type of license. The
25: requirement for fonts to remain under this license does not apply
26: to any document created using the fonts or their derivatives.
27: 
28: DEFINITIONS
29: "Font Software" refers to the set of files released by the Copyright
30: Holder(s) under this license and clearly marked as such. This may
31: include source files, build scripts and documentation.
32: 
33: "Reserved Font Name" refers to any names specified as such after the
34: copyright statement(s).
35: 
36: "Original Version" refers to the collection of Font Software components as
37: distributed by the Copyright Holder(s).
38: 
39: "Modified Version" refers to any derivative made by adding to, deleting,
40: or substituting -- in part or in whole -- any of the components of the
41: Original Version, by changing formats or by porting the Font Software to a
42: new environment.
43: 
44: "Author" refers to any designer, engineer, programmer, technical
45: writer or other person who contributed to the Font Software.
46: 
47: PERMISSION & CONDITIONS
48: Permission is hereby granted, free of charge, to any person obtaining
49: a copy of the Font Software, to use, study, copy, merge, embed, modify,
50: redistribute, and sell modified and unmodified copies of the Font
51: Software, subject to the following conditions:
52: 
53: 1) Neither the Font Software nor any of its individual components,
54: in Original or Modified Versions, may be sold by itself.
55: 
56: 2) Original or Modified Versions of the Font Software may be bundled,
57: redistributed and/or sold with any software, provided that each copy
58: contains the above copyright notice and this license. These can be
59: included either as stand-alone text files, human-readable headers or
60: in the appropriate machine-readable metadata fields within text or
61: binary files as long as those fields can be easily viewed by the user.
62: 
63: 3) No Modified Version of the Font Software may use the Reserved Font
64: Name(s) unless explicit written permission is granted by the corresponding
65: Copyright Holder. This restriction only applies to the primary font name as
66: presented to the users.
67: 
68: 4) The name(s) of the Copyright Holder(s) or the Author(s) of the Font
69: Software shall not be used to promote, endorse or advertise any
70: Modified Version, except to acknowledge the contribution(s) of the
71: Copyright Holder(s) and the Author(s) or with their explicit written
72: permission.
73: 
74: 5) The Font Software, modified or unmodified, in part or in whole,
75: must be distributed entirely under this license, and must not be
76: distributed under any other license. The requirement for fonts to
77: remain under this license does not apply to any document created
78: using the Font Software.
79: 
80: TERMINATION
81: This license becomes null and void if any of the above conditions are
82: not met.
83: 
84: DISCLAIMER
85: THE FONT SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
86: EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO ANY WARRANTIES OF
87: MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT
88: OF COPYRIGHT, PATENT, TRADEMARK, OR OTHER RIGHT. IN NO EVENT SHALL THE
89: COPYRIGHT HOLDER BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY,
90: INCLUDING ANY GENERAL, SPECIAL, INDIRECT, INCIDENTAL, OR CONSEQUENTIAL
91: DAMAGES, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING
92: FROM, OUT OF THE USE OR INABILITY TO USE THE FONT SOFTWARE OR FROM
93: OTHER DEALINGS IN THE FONT SOFTWARE.
````

## File: visual-composition/guides/canvas-design/canvas-fonts/CrimsonPro-OFL.txt
````
 1: Copyright 2018 The Crimson Pro Project Authors (https://github.com/Fonthausen/CrimsonPro)
 2: 
 3: This Font Software is licensed under the SIL Open Font License, Version 1.1.
 4: This license is copied below, and is also available with a FAQ at:
 5: https://openfontlicense.org
 6: 
 7: 
 8: -----------------------------------------------------------
 9: SIL OPEN FONT LICENSE Version 1.1 - 26 February 2007
10: -----------------------------------------------------------
11: 
12: PREAMBLE
13: The goals of the Open Font License (OFL) are to stimulate worldwide
14: development of collaborative font projects, to support the font creation
15: efforts of academic and linguistic communities, and to provide a free and
16: open framework in which fonts may be shared and improved in partnership
17: with others.
18: 
19: The OFL allows the licensed fonts to be used, studied, modified and
20: redistributed freely as long as they are not sold by themselves. The
21: fonts, including any derivative works, can be bundled, embedded, 
22: redistributed and/or sold with any software provided that any reserved
23: names are not used by derivative works. The fonts and derivatives,
24: however, cannot be released under any other type of license. The
25: requirement for fonts to remain under this license does not apply
26: to any document created using the fonts or their derivatives.
27: 
28: DEFINITIONS
29: "Font Software" refers to the set of files released by the Copyright
30: Holder(s) under this license and clearly marked as such. This may
31: include source files, build scripts and documentation.
32: 
33: "Reserved Font Name" refers to any names specified as such after the
34: copyright statement(s).
35: 
36: "Original Version" refers to the collection of Font Software components as
37: distributed by the Copyright Holder(s).
38: 
39: "Modified Version" refers to any derivative made by adding to, deleting,
40: or substituting -- in part or in whole -- any of the components of the
41: Original Version, by changing formats or by porting the Font Software to a
42: new environment.
43: 
44: "Author" refers to any designer, engineer, programmer, technical
45: writer or other person who contributed to the Font Software.
46: 
47: PERMISSION & CONDITIONS
48: Permission is hereby granted, free of charge, to any person obtaining
49: a copy of the Font Software, to use, study, copy, merge, embed, modify,
50: redistribute, and sell modified and unmodified copies of the Font
51: Software, subject to the following conditions:
52: 
53: 1) Neither the Font Software nor any of its individual components,
54: in Original or Modified Versions, may be sold by itself.
55: 
56: 2) Original or Modified Versions of the Font Software may be bundled,
57: redistributed and/or sold with any software, provided that each copy
58: contains the above copyright notice and this license. These can be
59: included either as stand-alone text files, human-readable headers or
60: in the appropriate machine-readable metadata fields within text or
61: binary files as long as those fields can be easily viewed by the user.
62: 
63: 3) No Modified Version of the Font Software may use the Reserved Font
64: Name(s) unless explicit written permission is granted by the corresponding
65: Copyright Holder. This restriction only applies to the primary font name as
66: presented to the users.
67: 
68: 4) The name(s) of the Copyright Holder(s) or the Author(s) of the Font
69: Software shall not be used to promote, endorse or advertise any
70: Modified Version, except to acknowledge the contribution(s) of the
71: Copyright Holder(s) and the Author(s) or with their explicit written
72: permission.
73: 
74: 5) The Font Software, modified or unmodified, in part or in whole,
75: must be distributed entirely under this license, and must not be
76: distributed under any other license. The requirement for fonts to
77: remain under this license does not apply to any document created
78: using the Font Software.
79: 
80: TERMINATION
81: This license becomes null and void if any of the above conditions are
82: not met.
83: 
84: DISCLAIMER
85: THE FONT SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
86: EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO ANY WARRANTIES OF
87: MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT
88: OF COPYRIGHT, PATENT, TRADEMARK, OR OTHER RIGHT. IN NO EVENT SHALL THE
89: COPYRIGHT HOLDER BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY,
90: INCLUDING ANY GENERAL, SPECIAL, INDIRECT, INCIDENTAL, OR CONSEQUENTIAL
91: DAMAGES, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING
92: FROM, OUT OF THE USE OR INABILITY TO USE THE FONT SOFTWARE OR FROM
93: OTHER DEALINGS IN THE FONT SOFTWARE.
````

## File: visual-composition/guides/canvas-design/canvas-fonts/DMMono-OFL.txt
````
 1: Copyright 2020 The DM Mono Project Authors (https://www.github.com/googlefonts/dm-mono)
 2: 
 3: This Font Software is licensed under the SIL Open Font License, Version 1.1.
 4: This license is copied below, and is also available with a FAQ at:
 5: https://openfontlicense.org
 6: 
 7: 
 8: -----------------------------------------------------------
 9: SIL OPEN FONT LICENSE Version 1.1 - 26 February 2007
10: -----------------------------------------------------------
11: 
12: PREAMBLE
13: The goals of the Open Font License (OFL) are to stimulate worldwide
14: development of collaborative font projects, to support the font creation
15: efforts of academic and linguistic communities, and to provide a free and
16: open framework in which fonts may be shared and improved in partnership
17: with others.
18: 
19: The OFL allows the licensed fonts to be used, studied, modified and
20: redistributed freely as long as they are not sold by themselves. The
21: fonts, including any derivative works, can be bundled, embedded, 
22: redistributed and/or sold with any software provided that any reserved
23: names are not used by derivative works. The fonts and derivatives,
24: however, cannot be released under any other type of license. The
25: requirement for fonts to remain under this license does not apply
26: to any document created using the fonts or their derivatives.
27: 
28: DEFINITIONS
29: "Font Software" refers to the set of files released by the Copyright
30: Holder(s) under this license and clearly marked as such. This may
31: include source files, build scripts and documentation.
32: 
33: "Reserved Font Name" refers to any names specified as such after the
34: copyright statement(s).
35: 
36: "Original Version" refers to the collection of Font Software components as
37: distributed by the Copyright Holder(s).
38: 
39: "Modified Version" refers to any derivative made by adding to, deleting,
40: or substituting -- in part or in whole -- any of the components of the
41: Original Version, by changing formats or by porting the Font Software to a
42: new environment.
43: 
44: "Author" refers to any designer, engineer, programmer, technical
45: writer or other person who contributed to the Font Software.
46: 
47: PERMISSION & CONDITIONS
48: Permission is hereby granted, free of charge, to any person obtaining
49: a copy of the Font Software, to use, study, copy, merge, embed, modify,
50: redistribute, and sell modified and unmodified copies of the Font
51: Software, subject to the following conditions:
52: 
53: 1) Neither the Font Software nor any of its individual components,
54: in Original or Modified Versions, may be sold by itself.
55: 
56: 2) Original or Modified Versions of the Font Software may be bundled,
57: redistributed and/or sold with any software, provided that each copy
58: contains the above copyright notice and this license. These can be
59: included either as stand-alone text files, human-readable headers or
60: in the appropriate machine-readable metadata fields within text or
61: binary files as long as those fields can be easily viewed by the user.
62: 
63: 3) No Modified Version of the Font Software may use the Reserved Font
64: Name(s) unless explicit written permission is granted by the corresponding
65: Copyright Holder. This restriction only applies to the primary font name as
66: presented to the users.
67: 
68: 4) The name(s) of the Copyright Holder(s) or the Author(s) of the Font
69: Software shall not be used to promote, endorse or advertise any
70: Modified Version, except to acknowledge the contribution(s) of the
71: Copyright Holder(s) and the Author(s) or with their explicit written
72: permission.
73: 
74: 5) The Font Software, modified or unmodified, in part or in whole,
75: must be distributed entirely under this license, and must not be
76: distributed under any other license. The requirement for fonts to
77: remain under this license does not apply to any document created
78: using the Font Software.
79: 
80: TERMINATION
81: This license becomes null and void if any of the above conditions are
82: not met.
83: 
84: DISCLAIMER
85: THE FONT SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
86: EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO ANY WARRANTIES OF
87: MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT
88: OF COPYRIGHT, PATENT, TRADEMARK, OR OTHER RIGHT. IN NO EVENT SHALL THE
89: COPYRIGHT HOLDER BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY,
90: INCLUDING ANY GENERAL, SPECIAL, INDIRECT, INCIDENTAL, OR CONSEQUENTIAL
91: DAMAGES, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING
92: FROM, OUT OF THE USE OR INABILITY TO USE THE FONT SOFTWARE OR FROM
93: OTHER DEALINGS IN THE FONT SOFTWARE.
````

## File: visual-composition/guides/canvas-design/canvas-fonts/EricaOne-OFL.txt
````
 1: Copyright (c) 2011 by LatinoType Limitada (luciano@latinotype.com), 
 2: with Reserved Font Names "Erica One"
 3: 
 4: This Font Software is licensed under the SIL Open Font License, Version 1.1.
 5: This license is copied below, and is also available with a FAQ at:
 6: https://openfontlicense.org
 7: 
 8: 
 9: -----------------------------------------------------------
10: SIL OPEN FONT LICENSE Version 1.1 - 26 February 2007
11: -----------------------------------------------------------
12: 
13: PREAMBLE
14: The goals of the Open Font License (OFL) are to stimulate worldwide
15: development of collaborative font projects, to support the font creation
16: efforts of academic and linguistic communities, and to provide a free and
17: open framework in which fonts may be shared and improved in partnership
18: with others.
19: 
20: The OFL allows the licensed fonts to be used, studied, modified and
21: redistributed freely as long as they are not sold by themselves. The
22: fonts, including any derivative works, can be bundled, embedded, 
23: redistributed and/or sold with any software provided that any reserved
24: names are not used by derivative works. The fonts and derivatives,
25: however, cannot be released under any other type of license. The
26: requirement for fonts to remain under this license does not apply
27: to any document created using the fonts or their derivatives.
28: 
29: DEFINITIONS
30: "Font Software" refers to the set of files released by the Copyright
31: Holder(s) under this license and clearly marked as such. This may
32: include source files, build scripts and documentation.
33: 
34: "Reserved Font Name" refers to any names specified as such after the
35: copyright statement(s).
36: 
37: "Original Version" refers to the collection of Font Software components as
38: distributed by the Copyright Holder(s).
39: 
40: "Modified Version" refers to any derivative made by adding to, deleting,
41: or substituting -- in part or in whole -- any of the components of the
42: Original Version, by changing formats or by porting the Font Software to a
43: new environment.
44: 
45: "Author" refers to any designer, engineer, programmer, technical
46: writer or other person who contributed to the Font Software.
47: 
48: PERMISSION & CONDITIONS
49: Permission is hereby granted, free of charge, to any person obtaining
50: a copy of the Font Software, to use, study, copy, merge, embed, modify,
51: redistribute, and sell modified and unmodified copies of the Font
52: Software, subject to the following conditions:
53: 
54: 1) Neither the Font Software nor any of its individual components,
55: in Original or Modified Versions, may be sold by itself.
56: 
57: 2) Original or Modified Versions of the Font Software may be bundled,
58: redistributed and/or sold with any software, provided that each copy
59: contains the above copyright notice and this license. These can be
60: included either as stand-alone text files, human-readable headers or
61: in the appropriate machine-readable metadata fields within text or
62: binary files as long as those fields can be easily viewed by the user.
63: 
64: 3) No Modified Version of the Font Software may use the Reserved Font
65: Name(s) unless explicit written permission is granted by the corresponding
66: Copyright Holder. This restriction only applies to the primary font name as
67: presented to the users.
68: 
69: 4) The name(s) of the Copyright Holder(s) or the Author(s) of the Font
70: Software shall not be used to promote, endorse or advertise any
71: Modified Version, except to acknowledge the contribution(s) of the
72: Copyright Holder(s) and the Author(s) or with their explicit written
73: permission.
74: 
75: 5) The Font Software, modified or unmodified, in part or in whole,
76: must be distributed entirely under this license, and must not be
77: distributed under any other license. The requirement for fonts to
78: remain under this license does not apply to any document created
79: using the Font Software.
80: 
81: TERMINATION
82: This license becomes null and void if any of the above conditions are
83: not met.
84: 
85: DISCLAIMER
86: THE FONT SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
87: EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO ANY WARRANTIES OF
88: MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT
89: OF COPYRIGHT, PATENT, TRADEMARK, OR OTHER RIGHT. IN NO EVENT SHALL THE
90: COPYRIGHT HOLDER BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY,
91: INCLUDING ANY GENERAL, SPECIAL, INDIRECT, INCIDENTAL, OR CONSEQUENTIAL
92: DAMAGES, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING
93: FROM, OUT OF THE USE OR INABILITY TO USE THE FONT SOFTWARE OR FROM
94: OTHER DEALINGS IN THE FONT SOFTWARE.
````

## File: visual-composition/guides/canvas-design/canvas-fonts/GeistMono-OFL.txt
````
 1: Copyright 2024 The Geist Project Authors (https://github.com/vercel/geist-font.git)
 2: 
 3: This Font Software is licensed under the SIL Open Font License, Version 1.1.
 4: This license is copied below, and is also available with a FAQ at:
 5: https://openfontlicense.org
 6: 
 7: 
 8: -----------------------------------------------------------
 9: SIL OPEN FONT LICENSE Version 1.1 - 26 February 2007
10: -----------------------------------------------------------
11: 
12: PREAMBLE
13: The goals of the Open Font License (OFL) are to stimulate worldwide
14: development of collaborative font projects, to support the font creation
15: efforts of academic and linguistic communities, and to provide a free and
16: open framework in which fonts may be shared and improved in partnership
17: with others.
18: 
19: The OFL allows the licensed fonts to be used, studied, modified and
20: redistributed freely as long as they are not sold by themselves. The
21: fonts, including any derivative works, can be bundled, embedded, 
22: redistributed and/or sold with any software provided that any reserved
23: names are not used by derivative works. The fonts and derivatives,
24: however, cannot be released under any other type of license. The
25: requirement for fonts to remain under this license does not apply
26: to any document created using the fonts or their derivatives.
27: 
28: DEFINITIONS
29: "Font Software" refers to the set of files released by the Copyright
30: Holder(s) under this license and clearly marked as such. This may
31: include source files, build scripts and documentation.
32: 
33: "Reserved Font Name" refers to any names specified as such after the
34: copyright statement(s).
35: 
36: "Original Version" refers to the collection of Font Software components as
37: distributed by the Copyright Holder(s).
38: 
39: "Modified Version" refers to any derivative made by adding to, deleting,
40: or substituting -- in part or in whole -- any of the components of the
41: Original Version, by changing formats or by porting the Font Software to a
42: new environment.
43: 
44: "Author" refers to any designer, engineer, programmer, technical
45: writer or other person who contributed to the Font Software.
46: 
47: PERMISSION & CONDITIONS
48: Permission is hereby granted, free of charge, to any person obtaining
49: a copy of the Font Software, to use, study, copy, merge, embed, modify,
50: redistribute, and sell modified and unmodified copies of the Font
51: Software, subject to the following conditions:
52: 
53: 1) Neither the Font Software nor any of its individual components,
54: in Original or Modified Versions, may be sold by itself.
55: 
56: 2) Original or Modified Versions of the Font Software may be bundled,
57: redistributed and/or sold with any software, provided that each copy
58: contains the above copyright notice and this license. These can be
59: included either as stand-alone text files, human-readable headers or
60: in the appropriate machine-readable metadata fields within text or
61: binary files as long as those fields can be easily viewed by the user.
62: 
63: 3) No Modified Version of the Font Software may use the Reserved Font
64: Name(s) unless explicit written permission is granted by the corresponding
65: Copyright Holder. This restriction only applies to the primary font name as
66: presented to the users.
67: 
68: 4) The name(s) of the Copyright Holder(s) or the Author(s) of the Font
69: Software shall not be used to promote, endorse or advertise any
70: Modified Version, except to acknowledge the contribution(s) of the
71: Copyright Holder(s) and the Author(s) or with their explicit written
72: permission.
73: 
74: 5) The Font Software, modified or unmodified, in part or in whole,
75: must be distributed entirely under this license, and must not be
76: distributed under any other license. The requirement for fonts to
77: remain under this license does not apply to any document created
78: using the Font Software.
79: 
80: TERMINATION
81: This license becomes null and void if any of the above conditions are
82: not met.
83: 
84: DISCLAIMER
85: THE FONT SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
86: EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO ANY WARRANTIES OF
87: MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT
88: OF COPYRIGHT, PATENT, TRADEMARK, OR OTHER RIGHT. IN NO EVENT SHALL THE
89: COPYRIGHT HOLDER BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY,
90: INCLUDING ANY GENERAL, SPECIAL, INDIRECT, INCIDENTAL, OR CONSEQUENTIAL
91: DAMAGES, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING
92: FROM, OUT OF THE USE OR INABILITY TO USE THE FONT SOFTWARE OR FROM
93: OTHER DEALINGS IN THE FONT SOFTWARE.
````

## File: visual-composition/guides/canvas-design/canvas-fonts/Gloock-OFL.txt
````
 1: Copyright 2022 The Gloock Project Authors (https://github.com/duartp/gloock)
 2: 
 3: This Font Software is licensed under the SIL Open Font License, Version 1.1.
 4: This license is copied below, and is also available with a FAQ at:
 5: https://openfontlicense.org
 6: 
 7: 
 8: -----------------------------------------------------------
 9: SIL OPEN FONT LICENSE Version 1.1 - 26 February 2007
10: -----------------------------------------------------------
11: 
12: PREAMBLE
13: The goals of the Open Font License (OFL) are to stimulate worldwide
14: development of collaborative font projects, to support the font creation
15: efforts of academic and linguistic communities, and to provide a free and
16: open framework in which fonts may be shared and improved in partnership
17: with others.
18: 
19: The OFL allows the licensed fonts to be used, studied, modified and
20: redistributed freely as long as they are not sold by themselves. The
21: fonts, including any derivative works, can be bundled, embedded, 
22: redistributed and/or sold with any software provided that any reserved
23: names are not used by derivative works. The fonts and derivatives,
24: however, cannot be released under any other type of license. The
25: requirement for fonts to remain under this license does not apply
26: to any document created using the fonts or their derivatives.
27: 
28: DEFINITIONS
29: "Font Software" refers to the set of files released by the Copyright
30: Holder(s) under this license and clearly marked as such. This may
31: include source files, build scripts and documentation.
32: 
33: "Reserved Font Name" refers to any names specified as such after the
34: copyright statement(s).
35: 
36: "Original Version" refers to the collection of Font Software components as
37: distributed by the Copyright Holder(s).
38: 
39: "Modified Version" refers to any derivative made by adding to, deleting,
40: or substituting -- in part or in whole -- any of the components of the
41: Original Version, by changing formats or by porting the Font Software to a
42: new environment.
43: 
44: "Author" refers to any designer, engineer, programmer, technical
45: writer or other person who contributed to the Font Software.
46: 
47: PERMISSION & CONDITIONS
48: Permission is hereby granted, free of charge, to any person obtaining
49: a copy of the Font Software, to use, study, copy, merge, embed, modify,
50: redistribute, and sell modified and unmodified copies of the Font
51: Software, subject to the following conditions:
52: 
53: 1) Neither the Font Software nor any of its individual components,
54: in Original or Modified Versions, may be sold by itself.
55: 
56: 2) Original or Modified Versions of the Font Software may be bundled,
57: redistributed and/or sold with any software, provided that each copy
58: contains the above copyright notice and this license. These can be
59: included either as stand-alone text files, human-readable headers or
60: in the appropriate machine-readable metadata fields within text or
61: binary files as long as those fields can be easily viewed by the user.
62: 
63: 3) No Modified Version of the Font Software may use the Reserved Font
64: Name(s) unless explicit written permission is granted by the corresponding
65: Copyright Holder. This restriction only applies to the primary font name as
66: presented to the users.
67: 
68: 4) The name(s) of the Copyright Holder(s) or the Author(s) of the Font
69: Software shall not be used to promote, endorse or advertise any
70: Modified Version, except to acknowledge the contribution(s) of the
71: Copyright Holder(s) and the Author(s) or with their explicit written
72: permission.
73: 
74: 5) The Font Software, modified or unmodified, in part or in whole,
75: must be distributed entirely under this license, and must not be
76: distributed under any other license. The requirement for fonts to
77: remain under this license does not apply to any document created
78: using the Font Software.
79: 
80: TERMINATION
81: This license becomes null and void if any of the above conditions are
82: not met.
83: 
84: DISCLAIMER
85: THE FONT SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
86: EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO ANY WARRANTIES OF
87: MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT
88: OF COPYRIGHT, PATENT, TRADEMARK, OR OTHER RIGHT. IN NO EVENT SHALL THE
89: COPYRIGHT HOLDER BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY,
90: INCLUDING ANY GENERAL, SPECIAL, INDIRECT, INCIDENTAL, OR CONSEQUENTIAL
91: DAMAGES, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING
92: FROM, OUT OF THE USE OR INABILITY TO USE THE FONT SOFTWARE OR FROM
93: OTHER DEALINGS IN THE FONT SOFTWARE.
````

## File: visual-composition/guides/canvas-design/canvas-fonts/IBMPlexMono-OFL.txt
````
 1: Copyright © 2017 IBM Corp. with Reserved Font Name "Plex"
 2: 
 3: This Font Software is licensed under the SIL Open Font License, Version 1.1.
 4: This license is copied below, and is also available with a FAQ at:
 5: https://openfontlicense.org
 6: 
 7: 
 8: -----------------------------------------------------------
 9: SIL OPEN FONT LICENSE Version 1.1 - 26 February 2007
10: -----------------------------------------------------------
11: 
12: PREAMBLE
13: The goals of the Open Font License (OFL) are to stimulate worldwide
14: development of collaborative font projects, to support the font creation
15: efforts of academic and linguistic communities, and to provide a free and
16: open framework in which fonts may be shared and improved in partnership
17: with others.
18: 
19: The OFL allows the licensed fonts to be used, studied, modified and
20: redistributed freely as long as they are not sold by themselves. The
21: fonts, including any derivative works, can be bundled, embedded, 
22: redistributed and/or sold with any software provided that any reserved
23: names are not used by derivative works. The fonts and derivatives,
24: however, cannot be released under any other type of license. The
25: requirement for fonts to remain under this license does not apply
26: to any document created using the fonts or their derivatives.
27: 
28: DEFINITIONS
29: "Font Software" refers to the set of files released by the Copyright
30: Holder(s) under this license and clearly marked as such. This may
31: include source files, build scripts and documentation.
32: 
33: "Reserved Font Name" refers to any names specified as such after the
34: copyright statement(s).
35: 
36: "Original Version" refers to the collection of Font Software components as
37: distributed by the Copyright Holder(s).
38: 
39: "Modified Version" refers to any derivative made by adding to, deleting,
40: or substituting -- in part or in whole -- any of the components of the
41: Original Version, by changing formats or by porting the Font Software to a
42: new environment.
43: 
44: "Author" refers to any designer, engineer, programmer, technical
45: writer or other person who contributed to the Font Software.
46: 
47: PERMISSION & CONDITIONS
48: Permission is hereby granted, free of charge, to any person obtaining
49: a copy of the Font Software, to use, study, copy, merge, embed, modify,
50: redistribute, and sell modified and unmodified copies of the Font
51: Software, subject to the following conditions:
52: 
53: 1) Neither the Font Software nor any of its individual components,
54: in Original or Modified Versions, may be sold by itself.
55: 
56: 2) Original or Modified Versions of the Font Software may be bundled,
57: redistributed and/or sold with any software, provided that each copy
58: contains the above copyright notice and this license. These can be
59: included either as stand-alone text files, human-readable headers or
60: in the appropriate machine-readable metadata fields within text or
61: binary files as long as those fields can be easily viewed by the user.
62: 
63: 3) No Modified Version of the Font Software may use the Reserved Font
64: Name(s) unless explicit written permission is granted by the corresponding
65: Copyright Holder. This restriction only applies to the primary font name as
66: presented to the users.
67: 
68: 4) The name(s) of the Copyright Holder(s) or the Author(s) of the Font
69: Software shall not be used to promote, endorse or advertise any
70: Modified Version, except to acknowledge the contribution(s) of the
71: Copyright Holder(s) and the Author(s) or with their explicit written
72: permission.
73: 
74: 5) The Font Software, modified or unmodified, in part or in whole,
75: must be distributed entirely under this license, and must not be
76: distributed under any other license. The requirement for fonts to
77: remain under this license does not apply to any document created
78: using the Font Software.
79: 
80: TERMINATION
81: This license becomes null and void if any of the above conditions are
82: not met.
83: 
84: DISCLAIMER
85: THE FONT SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
86: EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO ANY WARRANTIES OF
87: MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT
88: OF COPYRIGHT, PATENT, TRADEMARK, OR OTHER RIGHT. IN NO EVENT SHALL THE
89: COPYRIGHT HOLDER BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY,
90: INCLUDING ANY GENERAL, SPECIAL, INDIRECT, INCIDENTAL, OR CONSEQUENTIAL
91: DAMAGES, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING
92: FROM, OUT OF THE USE OR INABILITY TO USE THE FONT SOFTWARE OR FROM
93: OTHER DEALINGS IN THE FONT SOFTWARE.
````

## File: visual-composition/guides/canvas-design/canvas-fonts/InstrumentSans-OFL.txt
````
 1: Copyright 2022 The Instrument Sans Project Authors (https://github.com/Instrument/instrument-sans)
 2: 
 3: This Font Software is licensed under the SIL Open Font License, Version 1.1.
 4: This license is copied below, and is also available with a FAQ at:
 5: https://openfontlicense.org
 6: 
 7: 
 8: -----------------------------------------------------------
 9: SIL OPEN FONT LICENSE Version 1.1 - 26 February 2007
10: -----------------------------------------------------------
11: 
12: PREAMBLE
13: The goals of the Open Font License (OFL) are to stimulate worldwide
14: development of collaborative font projects, to support the font creation
15: efforts of academic and linguistic communities, and to provide a free and
16: open framework in which fonts may be shared and improved in partnership
17: with others.
18: 
19: The OFL allows the licensed fonts to be used, studied, modified and
20: redistributed freely as long as they are not sold by themselves. The
21: fonts, including any derivative works, can be bundled, embedded, 
22: redistributed and/or sold with any software provided that any reserved
23: names are not used by derivative works. The fonts and derivatives,
24: however, cannot be released under any other type of license. The
25: requirement for fonts to remain under this license does not apply
26: to any document created using the fonts or their derivatives.
27: 
28: DEFINITIONS
29: "Font Software" refers to the set of files released by the Copyright
30: Holder(s) under this license and clearly marked as such. This may
31: include source files, build scripts and documentation.
32: 
33: "Reserved Font Name" refers to any names specified as such after the
34: copyright statement(s).
35: 
36: "Original Version" refers to the collection of Font Software components as
37: distributed by the Copyright Holder(s).
38: 
39: "Modified Version" refers to any derivative made by adding to, deleting,
40: or substituting -- in part or in whole -- any of the components of the
41: Original Version, by changing formats or by porting the Font Software to a
42: new environment.
43: 
44: "Author" refers to any designer, engineer, programmer, technical
45: writer or other person who contributed to the Font Software.
46: 
47: PERMISSION & CONDITIONS
48: Permission is hereby granted, free of charge, to any person obtaining
49: a copy of the Font Software, to use, study, copy, merge, embed, modify,
50: redistribute, and sell modified and unmodified copies of the Font
51: Software, subject to the following conditions:
52: 
53: 1) Neither the Font Software nor any of its individual components,
54: in Original or Modified Versions, may be sold by itself.
55: 
56: 2) Original or Modified Versions of the Font Software may be bundled,
57: redistributed and/or sold with any software, provided that each copy
58: contains the above copyright notice and this license. These can be
59: included either as stand-alone text files, human-readable headers or
60: in the appropriate machine-readable metadata fields within text or
61: binary files as long as those fields can be easily viewed by the user.
62: 
63: 3) No Modified Version of the Font Software may use the Reserved Font
64: Name(s) unless explicit written permission is granted by the corresponding
65: Copyright Holder. This restriction only applies to the primary font name as
66: presented to the users.
67: 
68: 4) The name(s) of the Copyright Holder(s) or the Author(s) of the Font
69: Software shall not be used to promote, endorse or advertise any
70: Modified Version, except to acknowledge the contribution(s) of the
71: Copyright Holder(s) and the Author(s) or with their explicit written
72: permission.
73: 
74: 5) The Font Software, modified or unmodified, in part or in whole,
75: must be distributed entirely under this license, and must not be
76: distributed under any other license. The requirement for fonts to
77: remain under this license does not apply to any document created
78: using the Font Software.
79: 
80: TERMINATION
81: This license becomes null and void if any of the above conditions are
82: not met.
83: 
84: DISCLAIMER
85: THE FONT SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
86: EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO ANY WARRANTIES OF
87: MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT
88: OF COPYRIGHT, PATENT, TRADEMARK, OR OTHER RIGHT. IN NO EVENT SHALL THE
89: COPYRIGHT HOLDER BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY,
90: INCLUDING ANY GENERAL, SPECIAL, INDIRECT, INCIDENTAL, OR CONSEQUENTIAL
91: DAMAGES, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING
92: FROM, OUT OF THE USE OR INABILITY TO USE THE FONT SOFTWARE OR FROM
93: OTHER DEALINGS IN THE FONT SOFTWARE.
````

## File: visual-composition/guides/canvas-design/canvas-fonts/Italiana-OFL.txt
````
 1: Copyright (c) 2011, Santiago Orozco (hi@typemade.mx), with Reserved Font Name "Italiana".
 2: 
 3: This Font Software is licensed under the SIL Open Font License, Version 1.1.
 4: This license is copied below, and is also available with a FAQ at:
 5: https://openfontlicense.org
 6: 
 7: 
 8: -----------------------------------------------------------
 9: SIL OPEN FONT LICENSE Version 1.1 - 26 February 2007
10: -----------------------------------------------------------
11: 
12: PREAMBLE
13: The goals of the Open Font License (OFL) are to stimulate worldwide
14: development of collaborative font projects, to support the font creation
15: efforts of academic and linguistic communities, and to provide a free and
16: open framework in which fonts may be shared and improved in partnership
17: with others.
18: 
19: The OFL allows the licensed fonts to be used, studied, modified and
20: redistributed freely as long as they are not sold by themselves. The
21: fonts, including any derivative works, can be bundled, embedded, 
22: redistributed and/or sold with any software provided that any reserved
23: names are not used by derivative works. The fonts and derivatives,
24: however, cannot be released under any other type of license. The
25: requirement for fonts to remain under this license does not apply
26: to any document created using the fonts or their derivatives.
27: 
28: DEFINITIONS
29: "Font Software" refers to the set of files released by the Copyright
30: Holder(s) under this license and clearly marked as such. This may
31: include source files, build scripts and documentation.
32: 
33: "Reserved Font Name" refers to any names specified as such after the
34: copyright statement(s).
35: 
36: "Original Version" refers to the collection of Font Software components as
37: distributed by the Copyright Holder(s).
38: 
39: "Modified Version" refers to any derivative made by adding to, deleting,
40: or substituting -- in part or in whole -- any of the components of the
41: Original Version, by changing formats or by porting the Font Software to a
42: new environment.
43: 
44: "Author" refers to any designer, engineer, programmer, technical
45: writer or other person who contributed to the Font Software.
46: 
47: PERMISSION & CONDITIONS
48: Permission is hereby granted, free of charge, to any person obtaining
49: a copy of the Font Software, to use, study, copy, merge, embed, modify,
50: redistribute, and sell modified and unmodified copies of the Font
51: Software, subject to the following conditions:
52: 
53: 1) Neither the Font Software nor any of its individual components,
54: in Original or Modified Versions, may be sold by itself.
55: 
56: 2) Original or Modified Versions of the Font Software may be bundled,
57: redistributed and/or sold with any software, provided that each copy
58: contains the above copyright notice and this license. These can be
59: included either as stand-alone text files, human-readable headers or
60: in the appropriate machine-readable metadata fields within text or
61: binary files as long as those fields can be easily viewed by the user.
62: 
63: 3) No Modified Version of the Font Software may use the Reserved Font
64: Name(s) unless explicit written permission is granted by the corresponding
65: Copyright Holder. This restriction only applies to the primary font name as
66: presented to the users.
67: 
68: 4) The name(s) of the Copyright Holder(s) or the Author(s) of the Font
69: Software shall not be used to promote, endorse or advertise any
70: Modified Version, except to acknowledge the contribution(s) of the
71: Copyright Holder(s) and the Author(s) or with their explicit written
72: permission.
73: 
74: 5) The Font Software, modified or unmodified, in part or in whole,
75: must be distributed entirely under this license, and must not be
76: distributed under any other license. The requirement for fonts to
77: remain under this license does not apply to any document created
78: using the Font Software.
79: 
80: TERMINATION
81: This license becomes null and void if any of the above conditions are
82: not met.
83: 
84: DISCLAIMER
85: THE FONT SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
86: EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO ANY WARRANTIES OF
87: MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT
88: OF COPYRIGHT, PATENT, TRADEMARK, OR OTHER RIGHT. IN NO EVENT SHALL THE
89: COPYRIGHT HOLDER BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY,
90: INCLUDING ANY GENERAL, SPECIAL, INDIRECT, INCIDENTAL, OR CONSEQUENTIAL
91: DAMAGES, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING
92: FROM, OUT OF THE USE OR INABILITY TO USE THE FONT SOFTWARE OR FROM
93: OTHER DEALINGS IN THE FONT SOFTWARE.
````

## File: visual-composition/guides/canvas-design/canvas-fonts/JetBrainsMono-OFL.txt
````
 1: Copyright 2020 The JetBrains Mono Project Authors (https://github.com/JetBrains/JetBrainsMono)
 2: 
 3: This Font Software is licensed under the SIL Open Font License, Version 1.1.
 4: This license is copied below, and is also available with a FAQ at:
 5: https://openfontlicense.org
 6: 
 7: 
 8: -----------------------------------------------------------
 9: SIL OPEN FONT LICENSE Version 1.1 - 26 February 2007
10: -----------------------------------------------------------
11: 
12: PREAMBLE
13: The goals of the Open Font License (OFL) are to stimulate worldwide
14: development of collaborative font projects, to support the font creation
15: efforts of academic and linguistic communities, and to provide a free and
16: open framework in which fonts may be shared and improved in partnership
17: with others.
18: 
19: The OFL allows the licensed fonts to be used, studied, modified and
20: redistributed freely as long as they are not sold by themselves. The
21: fonts, including any derivative works, can be bundled, embedded, 
22: redistributed and/or sold with any software provided that any reserved
23: names are not used by derivative works. The fonts and derivatives,
24: however, cannot be released under any other type of license. The
25: requirement for fonts to remain under this license does not apply
26: to any document created using the fonts or their derivatives.
27: 
28: DEFINITIONS
29: "Font Software" refers to the set of files released by the Copyright
30: Holder(s) under this license and clearly marked as such. This may
31: include source files, build scripts and documentation.
32: 
33: "Reserved Font Name" refers to any names specified as such after the
34: copyright statement(s).
35: 
36: "Original Version" refers to the collection of Font Software components as
37: distributed by the Copyright Holder(s).
38: 
39: "Modified Version" refers to any derivative made by adding to, deleting,
40: or substituting -- in part or in whole -- any of the components of the
41: Original Version, by changing formats or by porting the Font Software to a
42: new environment.
43: 
44: "Author" refers to any designer, engineer, programmer, technical
45: writer or other person who contributed to the Font Software.
46: 
47: PERMISSION & CONDITIONS
48: Permission is hereby granted, free of charge, to any person obtaining
49: a copy of the Font Software, to use, study, copy, merge, embed, modify,
50: redistribute, and sell modified and unmodified copies of the Font
51: Software, subject to the following conditions:
52: 
53: 1) Neither the Font Software nor any of its individual components,
54: in Original or Modified Versions, may be sold by itself.
55: 
56: 2) Original or Modified Versions of the Font Software may be bundled,
57: redistributed and/or sold with any software, provided that each copy
58: contains the above copyright notice and this license. These can be
59: included either as stand-alone text files, human-readable headers or
60: in the appropriate machine-readable metadata fields within text or
61: binary files as long as those fields can be easily viewed by the user.
62: 
63: 3) No Modified Version of the Font Software may use the Reserved Font
64: Name(s) unless explicit written permission is granted by the corresponding
65: Copyright Holder. This restriction only applies to the primary font name as
66: presented to the users.
67: 
68: 4) The name(s) of the Copyright Holder(s) or the Author(s) of the Font
69: Software shall not be used to promote, endorse or advertise any
70: Modified Version, except to acknowledge the contribution(s) of the
71: Copyright Holder(s) and the Author(s) or with their explicit written
72: permission.
73: 
74: 5) The Font Software, modified or unmodified, in part or in whole,
75: must be distributed entirely under this license, and must not be
76: distributed under any other license. The requirement for fonts to
77: remain under this license does not apply to any document created
78: using the Font Software.
79: 
80: TERMINATION
81: This license becomes null and void if any of the above conditions are
82: not met.
83: 
84: DISCLAIMER
85: THE FONT SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
86: EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO ANY WARRANTIES OF
87: MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT
88: OF COPYRIGHT, PATENT, TRADEMARK, OR OTHER RIGHT. IN NO EVENT SHALL THE
89: COPYRIGHT HOLDER BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY,
90: INCLUDING ANY GENERAL, SPECIAL, INDIRECT, INCIDENTAL, OR CONSEQUENTIAL
91: DAMAGES, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING
92: FROM, OUT OF THE USE OR INABILITY TO USE THE FONT SOFTWARE OR FROM
93: OTHER DEALINGS IN THE FONT SOFTWARE.
````

## File: visual-composition/guides/canvas-design/canvas-fonts/Jura-OFL.txt
````
 1: Copyright 2019 The Jura Project Authors (https://github.com/ossobuffo/jura)
 2: 
 3: This Font Software is licensed under the SIL Open Font License, Version 1.1.
 4: This license is copied below, and is also available with a FAQ at:
 5: https://openfontlicense.org
 6: 
 7: 
 8: -----------------------------------------------------------
 9: SIL OPEN FONT LICENSE Version 1.1 - 26 February 2007
10: -----------------------------------------------------------
11: 
12: PREAMBLE
13: The goals of the Open Font License (OFL) are to stimulate worldwide
14: development of collaborative font projects, to support the font creation
15: efforts of academic and linguistic communities, and to provide a free and
16: open framework in which fonts may be shared and improved in partnership
17: with others.
18: 
19: The OFL allows the licensed fonts to be used, studied, modified and
20: redistributed freely as long as they are not sold by themselves. The
21: fonts, including any derivative works, can be bundled, embedded, 
22: redistributed and/or sold with any software provided that any reserved
23: names are not used by derivative works. The fonts and derivatives,
24: however, cannot be released under any other type of license. The
25: requirement for fonts to remain under this license does not apply
26: to any document created using the fonts or their derivatives.
27: 
28: DEFINITIONS
29: "Font Software" refers to the set of files released by the Copyright
30: Holder(s) under this license and clearly marked as such. This may
31: include source files, build scripts and documentation.
32: 
33: "Reserved Font Name" refers to any names specified as such after the
34: copyright statement(s).
35: 
36: "Original Version" refers to the collection of Font Software components as
37: distributed by the Copyright Holder(s).
38: 
39: "Modified Version" refers to any derivative made by adding to, deleting,
40: or substituting -- in part or in whole -- any of the components of the
41: Original Version, by changing formats or by porting the Font Software to a
42: new environment.
43: 
44: "Author" refers to any designer, engineer, programmer, technical
45: writer or other person who contributed to the Font Software.
46: 
47: PERMISSION & CONDITIONS
48: Permission is hereby granted, free of charge, to any person obtaining
49: a copy of the Font Software, to use, study, copy, merge, embed, modify,
50: redistribute, and sell modified and unmodified copies of the Font
51: Software, subject to the following conditions:
52: 
53: 1) Neither the Font Software nor any of its individual components,
54: in Original or Modified Versions, may be sold by itself.
55: 
56: 2) Original or Modified Versions of the Font Software may be bundled,
57: redistributed and/or sold with any software, provided that each copy
58: contains the above copyright notice and this license. These can be
59: included either as stand-alone text files, human-readable headers or
60: in the appropriate machine-readable metadata fields within text or
61: binary files as long as those fields can be easily viewed by the user.
62: 
63: 3) No Modified Version of the Font Software may use the Reserved Font
64: Name(s) unless explicit written permission is granted by the corresponding
65: Copyright Holder. This restriction only applies to the primary font name as
66: presented to the users.
67: 
68: 4) The name(s) of the Copyright Holder(s) or the Author(s) of the Font
69: Software shall not be used to promote, endorse or advertise any
70: Modified Version, except to acknowledge the contribution(s) of the
71: Copyright Holder(s) and the Author(s) or with their explicit written
72: permission.
73: 
74: 5) The Font Software, modified or unmodified, in part or in whole,
75: must be distributed entirely under this license, and must not be
76: distributed under any other license. The requirement for fonts to
77: remain under this license does not apply to any document created
78: using the Font Software.
79: 
80: TERMINATION
81: This license becomes null and void if any of the above conditions are
82: not met.
83: 
84: DISCLAIMER
85: THE FONT SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
86: EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO ANY WARRANTIES OF
87: MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT
88: OF COPYRIGHT, PATENT, TRADEMARK, OR OTHER RIGHT. IN NO EVENT SHALL THE
89: COPYRIGHT HOLDER BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY,
90: INCLUDING ANY GENERAL, SPECIAL, INDIRECT, INCIDENTAL, OR CONSEQUENTIAL
91: DAMAGES, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING
92: FROM, OUT OF THE USE OR INABILITY TO USE THE FONT SOFTWARE OR FROM
93: OTHER DEALINGS IN THE FONT SOFTWARE.
````

## File: visual-composition/guides/canvas-design/canvas-fonts/LibreBaskerville-OFL.txt
````
 1: Copyright 2012 The Libre Baskerville Project Authors (https://github.com/impallari/Libre-Baskerville) with Reserved Font Name Libre Baskerville.
 2: 
 3: This Font Software is licensed under the SIL Open Font License, Version 1.1.
 4: This license is copied below, and is also available with a FAQ at:
 5: https://openfontlicense.org
 6: 
 7: 
 8: -----------------------------------------------------------
 9: SIL OPEN FONT LICENSE Version 1.1 - 26 February 2007
10: -----------------------------------------------------------
11: 
12: PREAMBLE
13: The goals of the Open Font License (OFL) are to stimulate worldwide
14: development of collaborative font projects, to support the font creation
15: efforts of academic and linguistic communities, and to provide a free and
16: open framework in which fonts may be shared and improved in partnership
17: with others.
18: 
19: The OFL allows the licensed fonts to be used, studied, modified and
20: redistributed freely as long as they are not sold by themselves. The
21: fonts, including any derivative works, can be bundled, embedded, 
22: redistributed and/or sold with any software provided that any reserved
23: names are not used by derivative works. The fonts and derivatives,
24: however, cannot be released under any other type of license. The
25: requirement for fonts to remain under this license does not apply
26: to any document created using the fonts or their derivatives.
27: 
28: DEFINITIONS
29: "Font Software" refers to the set of files released by the Copyright
30: Holder(s) under this license and clearly marked as such. This may
31: include source files, build scripts and documentation.
32: 
33: "Reserved Font Name" refers to any names specified as such after the
34: copyright statement(s).
35: 
36: "Original Version" refers to the collection of Font Software components as
37: distributed by the Copyright Holder(s).
38: 
39: "Modified Version" refers to any derivative made by adding to, deleting,
40: or substituting -- in part or in whole -- any of the components of the
41: Original Version, by changing formats or by porting the Font Software to a
42: new environment.
43: 
44: "Author" refers to any designer, engineer, programmer, technical
45: writer or other person who contributed to the Font Software.
46: 
47: PERMISSION & CONDITIONS
48: Permission is hereby granted, free of charge, to any person obtaining
49: a copy of the Font Software, to use, study, copy, merge, embed, modify,
50: redistribute, and sell modified and unmodified copies of the Font
51: Software, subject to the following conditions:
52: 
53: 1) Neither the Font Software nor any of its individual components,
54: in Original or Modified Versions, may be sold by itself.
55: 
56: 2) Original or Modified Versions of the Font Software may be bundled,
57: redistributed and/or sold with any software, provided that each copy
58: contains the above copyright notice and this license. These can be
59: included either as stand-alone text files, human-readable headers or
60: in the appropriate machine-readable metadata fields within text or
61: binary files as long as those fields can be easily viewed by the user.
62: 
63: 3) No Modified Version of the Font Software may use the Reserved Font
64: Name(s) unless explicit written permission is granted by the corresponding
65: Copyright Holder. This restriction only applies to the primary font name as
66: presented to the users.
67: 
68: 4) The name(s) of the Copyright Holder(s) or the Author(s) of the Font
69: Software shall not be used to promote, endorse or advertise any
70: Modified Version, except to acknowledge the contribution(s) of the
71: Copyright Holder(s) and the Author(s) or with their explicit written
72: permission.
73: 
74: 5) The Font Software, modified or unmodified, in part or in whole,
75: must be distributed entirely under this license, and must not be
76: distributed under any other license. The requirement for fonts to
77: remain under this license does not apply to any document created
78: using the Font Software.
79: 
80: TERMINATION
81: This license becomes null and void if any of the above conditions are
82: not met.
83: 
84: DISCLAIMER
85: THE FONT SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
86: EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO ANY WARRANTIES OF
87: MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT
88: OF COPYRIGHT, PATENT, TRADEMARK, OR OTHER RIGHT. IN NO EVENT SHALL THE
89: COPYRIGHT HOLDER BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY,
90: INCLUDING ANY GENERAL, SPECIAL, INDIRECT, INCIDENTAL, OR CONSEQUENTIAL
91: DAMAGES, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING
92: FROM, OUT OF THE USE OR INABILITY TO USE THE FONT SOFTWARE OR FROM
93: OTHER DEALINGS IN THE FONT SOFTWARE.
````

## File: visual-composition/guides/canvas-design/canvas-fonts/Lora-OFL.txt
````
 1: Copyright 2011 The Lora Project Authors (https://github.com/cyrealtype/Lora-Cyrillic), with Reserved Font Name "Lora".
 2: 
 3: This Font Software is licensed under the SIL Open Font License, Version 1.1.
 4: This license is copied below, and is also available with a FAQ at:
 5: https://openfontlicense.org
 6: 
 7: 
 8: -----------------------------------------------------------
 9: SIL OPEN FONT LICENSE Version 1.1 - 26 February 2007
10: -----------------------------------------------------------
11: 
12: PREAMBLE
13: The goals of the Open Font License (OFL) are to stimulate worldwide
14: development of collaborative font projects, to support the font creation
15: efforts of academic and linguistic communities, and to provide a free and
16: open framework in which fonts may be shared and improved in partnership
17: with others.
18: 
19: The OFL allows the licensed fonts to be used, studied, modified and
20: redistributed freely as long as they are not sold by themselves. The
21: fonts, including any derivative works, can be bundled, embedded, 
22: redistributed and/or sold with any software provided that any reserved
23: names are not used by derivative works. The fonts and derivatives,
24: however, cannot be released under any other type of license. The
25: requirement for fonts to remain under this license does not apply
26: to any document created using the fonts or their derivatives.
27: 
28: DEFINITIONS
29: "Font Software" refers to the set of files released by the Copyright
30: Holder(s) under this license and clearly marked as such. This may
31: include source files, build scripts and documentation.
32: 
33: "Reserved Font Name" refers to any names specified as such after the
34: copyright statement(s).
35: 
36: "Original Version" refers to the collection of Font Software components as
37: distributed by the Copyright Holder(s).
38: 
39: "Modified Version" refers to any derivative made by adding to, deleting,
40: or substituting -- in part or in whole -- any of the components of the
41: Original Version, by changing formats or by porting the Font Software to a
42: new environment.
43: 
44: "Author" refers to any designer, engineer, programmer, technical
45: writer or other person who contributed to the Font Software.
46: 
47: PERMISSION & CONDITIONS
48: Permission is hereby granted, free of charge, to any person obtaining
49: a copy of the Font Software, to use, study, copy, merge, embed, modify,
50: redistribute, and sell modified and unmodified copies of the Font
51: Software, subject to the following conditions:
52: 
53: 1) Neither the Font Software nor any of its individual components,
54: in Original or Modified Versions, may be sold by itself.
55: 
56: 2) Original or Modified Versions of the Font Software may be bundled,
57: redistributed and/or sold with any software, provided that each copy
58: contains the above copyright notice and this license. These can be
59: included either as stand-alone text files, human-readable headers or
60: in the appropriate machine-readable metadata fields within text or
61: binary files as long as those fields can be easily viewed by the user.
62: 
63: 3) No Modified Version of the Font Software may use the Reserved Font
64: Name(s) unless explicit written permission is granted by the corresponding
65: Copyright Holder. This restriction only applies to the primary font name as
66: presented to the users.
67: 
68: 4) The name(s) of the Copyright Holder(s) or the Author(s) of the Font
69: Software shall not be used to promote, endorse or advertise any
70: Modified Version, except to acknowledge the contribution(s) of the
71: Copyright Holder(s) and the Author(s) or with their explicit written
72: permission.
73: 
74: 5) The Font Software, modified or unmodified, in part or in whole,
75: must be distributed entirely under this license, and must not be
76: distributed under any other license. The requirement for fonts to
77: remain under this license does not apply to any document created
78: using the Font Software.
79: 
80: TERMINATION
81: This license becomes null and void if any of the above conditions are
82: not met.
83: 
84: DISCLAIMER
85: THE FONT SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
86: EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO ANY WARRANTIES OF
87: MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT
88: OF COPYRIGHT, PATENT, TRADEMARK, OR OTHER RIGHT. IN NO EVENT SHALL THE
89: COPYRIGHT HOLDER BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY,
90: INCLUDING ANY GENERAL, SPECIAL, INDIRECT, INCIDENTAL, OR CONSEQUENTIAL
91: DAMAGES, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING
92: FROM, OUT OF THE USE OR INABILITY TO USE THE FONT SOFTWARE OR FROM
93: OTHER DEALINGS IN THE FONT SOFTWARE.
````

## File: visual-composition/guides/canvas-design/canvas-fonts/NationalPark-OFL.txt
````
 1: Copyright 2025 The National Park Project Authors (https://github.com/benhoepner/National-Park)
 2: 
 3: This Font Software is licensed under the SIL Open Font License, Version 1.1.
 4: This license is copied below, and is also available with a FAQ at:
 5: https://openfontlicense.org
 6: 
 7: 
 8: -----------------------------------------------------------
 9: SIL OPEN FONT LICENSE Version 1.1 - 26 February 2007
10: -----------------------------------------------------------
11: 
12: PREAMBLE
13: The goals of the Open Font License (OFL) are to stimulate worldwide
14: development of collaborative font projects, to support the font creation
15: efforts of academic and linguistic communities, and to provide a free and
16: open framework in which fonts may be shared and improved in partnership
17: with others.
18: 
19: The OFL allows the licensed fonts to be used, studied, modified and
20: redistributed freely as long as they are not sold by themselves. The
21: fonts, including any derivative works, can be bundled, embedded, 
22: redistributed and/or sold with any software provided that any reserved
23: names are not used by derivative works. The fonts and derivatives,
24: however, cannot be released under any other type of license. The
25: requirement for fonts to remain under this license does not apply
26: to any document created using the fonts or their derivatives.
27: 
28: DEFINITIONS
29: "Font Software" refers to the set of files released by the Copyright
30: Holder(s) under this license and clearly marked as such. This may
31: include source files, build scripts and documentation.
32: 
33: "Reserved Font Name" refers to any names specified as such after the
34: copyright statement(s).
35: 
36: "Original Version" refers to the collection of Font Software components as
37: distributed by the Copyright Holder(s).
38: 
39: "Modified Version" refers to any derivative made by adding to, deleting,
40: or substituting -- in part or in whole -- any of the components of the
41: Original Version, by changing formats or by porting the Font Software to a
42: new environment.
43: 
44: "Author" refers to any designer, engineer, programmer, technical
45: writer or other person who contributed to the Font Software.
46: 
47: PERMISSION & CONDITIONS
48: Permission is hereby granted, free of charge, to any person obtaining
49: a copy of the Font Software, to use, study, copy, merge, embed, modify,
50: redistribute, and sell modified and unmodified copies of the Font
51: Software, subject to the following conditions:
52: 
53: 1) Neither the Font Software nor any of its individual components,
54: in Original or Modified Versions, may be sold by itself.
55: 
56: 2) Original or Modified Versions of the Font Software may be bundled,
57: redistributed and/or sold with any software, provided that each copy
58: contains the above copyright notice and this license. These can be
59: included either as stand-alone text files, human-readable headers or
60: in the appropriate machine-readable metadata fields within text or
61: binary files as long as those fields can be easily viewed by the user.
62: 
63: 3) No Modified Version of the Font Software may use the Reserved Font
64: Name(s) unless explicit written permission is granted by the corresponding
65: Copyright Holder. This restriction only applies to the primary font name as
66: presented to the users.
67: 
68: 4) The name(s) of the Copyright Holder(s) or the Author(s) of the Font
69: Software shall not be used to promote, endorse or advertise any
70: Modified Version, except to acknowledge the contribution(s) of the
71: Copyright Holder(s) and the Author(s) or with their explicit written
72: permission.
73: 
74: 5) The Font Software, modified or unmodified, in part or in whole,
75: must be distributed entirely under this license, and must not be
76: distributed under any other license. The requirement for fonts to
77: remain under this license does not apply to any document created
78: using the Font Software.
79: 
80: TERMINATION
81: This license becomes null and void if any of the above conditions are
82: not met.
83: 
84: DISCLAIMER
85: THE FONT SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
86: EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO ANY WARRANTIES OF
87: MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT
88: OF COPYRIGHT, PATENT, TRADEMARK, OR OTHER RIGHT. IN NO EVENT SHALL THE
89: COPYRIGHT HOLDER BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY,
90: INCLUDING ANY GENERAL, SPECIAL, INDIRECT, INCIDENTAL, OR CONSEQUENTIAL
91: DAMAGES, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING
92: FROM, OUT OF THE USE OR INABILITY TO USE THE FONT SOFTWARE OR FROM
93: OTHER DEALINGS IN THE FONT SOFTWARE.
````

## File: visual-composition/guides/canvas-design/canvas-fonts/NothingYouCouldDo-OFL.txt
````
 1: Copyright (c) 2010, Kimberly Geswein (kimberlygeswein.com)
 2: 
 3: This Font Software is licensed under the SIL Open Font License, Version 1.1.
 4: This license is copied below, and is also available with a FAQ at:
 5: https://openfontlicense.org
 6: 
 7: 
 8: -----------------------------------------------------------
 9: SIL OPEN FONT LICENSE Version 1.1 - 26 February 2007
10: -----------------------------------------------------------
11: 
12: PREAMBLE
13: The goals of the Open Font License (OFL) are to stimulate worldwide
14: development of collaborative font projects, to support the font creation
15: efforts of academic and linguistic communities, and to provide a free and
16: open framework in which fonts may be shared and improved in partnership
17: with others.
18: 
19: The OFL allows the licensed fonts to be used, studied, modified and
20: redistributed freely as long as they are not sold by themselves. The
21: fonts, including any derivative works, can be bundled, embedded, 
22: redistributed and/or sold with any software provided that any reserved
23: names are not used by derivative works. The fonts and derivatives,
24: however, cannot be released under any other type of license. The
25: requirement for fonts to remain under this license does not apply
26: to any document created using the fonts or their derivatives.
27: 
28: DEFINITIONS
29: "Font Software" refers to the set of files released by the Copyright
30: Holder(s) under this license and clearly marked as such. This may
31: include source files, build scripts and documentation.
32: 
33: "Reserved Font Name" refers to any names specified as such after the
34: copyright statement(s).
35: 
36: "Original Version" refers to the collection of Font Software components as
37: distributed by the Copyright Holder(s).
38: 
39: "Modified Version" refers to any derivative made by adding to, deleting,
40: or substituting -- in part or in whole -- any of the components of the
41: Original Version, by changing formats or by porting the Font Software to a
42: new environment.
43: 
44: "Author" refers to any designer, engineer, programmer, technical
45: writer or other person who contributed to the Font Software.
46: 
47: PERMISSION & CONDITIONS
48: Permission is hereby granted, free of charge, to any person obtaining
49: a copy of the Font Software, to use, study, copy, merge, embed, modify,
50: redistribute, and sell modified and unmodified copies of the Font
51: Software, subject to the following conditions:
52: 
53: 1) Neither the Font Software nor any of its individual components,
54: in Original or Modified Versions, may be sold by itself.
55: 
56: 2) Original or Modified Versions of the Font Software may be bundled,
57: redistributed and/or sold with any software, provided that each copy
58: contains the above copyright notice and this license. These can be
59: included either as stand-alone text files, human-readable headers or
60: in the appropriate machine-readable metadata fields within text or
61: binary files as long as those fields can be easily viewed by the user.
62: 
63: 3) No Modified Version of the Font Software may use the Reserved Font
64: Name(s) unless explicit written permission is granted by the corresponding
65: Copyright Holder. This restriction only applies to the primary font name as
66: presented to the users.
67: 
68: 4) The name(s) of the Copyright Holder(s) or the Author(s) of the Font
69: Software shall not be used to promote, endorse or advertise any
70: Modified Version, except to acknowledge the contribution(s) of the
71: Copyright Holder(s) and the Author(s) or with their explicit written
72: permission.
73: 
74: 5) The Font Software, modified or unmodified, in part or in whole,
75: must be distributed entirely under this license, and must not be
76: distributed under any other license. The requirement for fonts to
77: remain under this license does not apply to any document created
78: using the Font Software.
79: 
80: TERMINATION
81: This license becomes null and void if any of the above conditions are
82: not met.
83: 
84: DISCLAIMER
85: THE FONT SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
86: EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO ANY WARRANTIES OF
87: MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT
88: OF COPYRIGHT, PATENT, TRADEMARK, OR OTHER RIGHT. IN NO EVENT SHALL THE
89: COPYRIGHT HOLDER BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY,
90: INCLUDING ANY GENERAL, SPECIAL, INDIRECT, INCIDENTAL, OR CONSEQUENTIAL
91: DAMAGES, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING
92: FROM, OUT OF THE USE OR INABILITY TO USE THE FONT SOFTWARE OR FROM
93: OTHER DEALINGS IN THE FONT SOFTWARE.
````

## File: visual-composition/guides/canvas-design/canvas-fonts/Outfit-OFL.txt
````
 1: Copyright 2021 The Outfit Project Authors (https://github.com/Outfitio/Outfit-Fonts)
 2: 
 3: This Font Software is licensed under the SIL Open Font License, Version 1.1.
 4: This license is copied below, and is also available with a FAQ at:
 5: https://openfontlicense.org
 6: 
 7: 
 8: -----------------------------------------------------------
 9: SIL OPEN FONT LICENSE Version 1.1 - 26 February 2007
10: -----------------------------------------------------------
11: 
12: PREAMBLE
13: The goals of the Open Font License (OFL) are to stimulate worldwide
14: development of collaborative font projects, to support the font creation
15: efforts of academic and linguistic communities, and to provide a free and
16: open framework in which fonts may be shared and improved in partnership
17: with others.
18: 
19: The OFL allows the licensed fonts to be used, studied, modified and
20: redistributed freely as long as they are not sold by themselves. The
21: fonts, including any derivative works, can be bundled, embedded, 
22: redistributed and/or sold with any software provided that any reserved
23: names are not used by derivative works. The fonts and derivatives,
24: however, cannot be released under any other type of license. The
25: requirement for fonts to remain under this license does not apply
26: to any document created using the fonts or their derivatives.
27: 
28: DEFINITIONS
29: "Font Software" refers to the set of files released by the Copyright
30: Holder(s) under this license and clearly marked as such. This may
31: include source files, build scripts and documentation.
32: 
33: "Reserved Font Name" refers to any names specified as such after the
34: copyright statement(s).
35: 
36: "Original Version" refers to the collection of Font Software components as
37: distributed by the Copyright Holder(s).
38: 
39: "Modified Version" refers to any derivative made by adding to, deleting,
40: or substituting -- in part or in whole -- any of the components of the
41: Original Version, by changing formats or by porting the Font Software to a
42: new environment.
43: 
44: "Author" refers to any designer, engineer, programmer, technical
45: writer or other person who contributed to the Font Software.
46: 
47: PERMISSION & CONDITIONS
48: Permission is hereby granted, free of charge, to any person obtaining
49: a copy of the Font Software, to use, study, copy, merge, embed, modify,
50: redistribute, and sell modified and unmodified copies of the Font
51: Software, subject to the following conditions:
52: 
53: 1) Neither the Font Software nor any of its individual components,
54: in Original or Modified Versions, may be sold by itself.
55: 
56: 2) Original or Modified Versions of the Font Software may be bundled,
57: redistributed and/or sold with any software, provided that each copy
58: contains the above copyright notice and this license. These can be
59: included either as stand-alone text files, human-readable headers or
60: in the appropriate machine-readable metadata fields within text or
61: binary files as long as those fields can be easily viewed by the user.
62: 
63: 3) No Modified Version of the Font Software may use the Reserved Font
64: Name(s) unless explicit written permission is granted by the corresponding
65: Copyright Holder. This restriction only applies to the primary font name as
66: presented to the users.
67: 
68: 4) The name(s) of the Copyright Holder(s) or the Author(s) of the Font
69: Software shall not be used to promote, endorse or advertise any
70: Modified Version, except to acknowledge the contribution(s) of the
71: Copyright Holder(s) and the Author(s) or with their explicit written
72: permission.
73: 
74: 5) The Font Software, modified or unmodified, in part or in whole,
75: must be distributed entirely under this license, and must not be
76: distributed under any other license. The requirement for fonts to
77: remain under this license does not apply to any document created
78: using the Font Software.
79: 
80: TERMINATION
81: This license becomes null and void if any of the above conditions are
82: not met.
83: 
84: DISCLAIMER
85: THE FONT SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
86: EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO ANY WARRANTIES OF
87: MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT
88: OF COPYRIGHT, PATENT, TRADEMARK, OR OTHER RIGHT. IN NO EVENT SHALL THE
89: COPYRIGHT HOLDER BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY,
90: INCLUDING ANY GENERAL, SPECIAL, INDIRECT, INCIDENTAL, OR CONSEQUENTIAL
91: DAMAGES, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING
92: FROM, OUT OF THE USE OR INABILITY TO USE THE FONT SOFTWARE OR FROM
93: OTHER DEALINGS IN THE FONT SOFTWARE.
````

## File: visual-composition/guides/canvas-design/canvas-fonts/PixelifySans-OFL.txt
````
 1: Copyright 2021 The Pixelify Sans Project Authors (https://github.com/eifetx/Pixelify-Sans)
 2: 
 3: This Font Software is licensed under the SIL Open Font License, Version 1.1.
 4: This license is copied below, and is also available with a FAQ at:
 5: https://openfontlicense.org
 6: 
 7: 
 8: -----------------------------------------------------------
 9: SIL OPEN FONT LICENSE Version 1.1 - 26 February 2007
10: -----------------------------------------------------------
11: 
12: PREAMBLE
13: The goals of the Open Font License (OFL) are to stimulate worldwide
14: development of collaborative font projects, to support the font creation
15: efforts of academic and linguistic communities, and to provide a free and
16: open framework in which fonts may be shared and improved in partnership
17: with others.
18: 
19: The OFL allows the licensed fonts to be used, studied, modified and
20: redistributed freely as long as they are not sold by themselves. The
21: fonts, including any derivative works, can be bundled, embedded, 
22: redistributed and/or sold with any software provided that any reserved
23: names are not used by derivative works. The fonts and derivatives,
24: however, cannot be released under any other type of license. The
25: requirement for fonts to remain under this license does not apply
26: to any document created using the fonts or their derivatives.
27: 
28: DEFINITIONS
29: "Font Software" refers to the set of files released by the Copyright
30: Holder(s) under this license and clearly marked as such. This may
31: include source files, build scripts and documentation.
32: 
33: "Reserved Font Name" refers to any names specified as such after the
34: copyright statement(s).
35: 
36: "Original Version" refers to the collection of Font Software components as
37: distributed by the Copyright Holder(s).
38: 
39: "Modified Version" refers to any derivative made by adding to, deleting,
40: or substituting -- in part or in whole -- any of the components of the
41: Original Version, by changing formats or by porting the Font Software to a
42: new environment.
43: 
44: "Author" refers to any designer, engineer, programmer, technical
45: writer or other person who contributed to the Font Software.
46: 
47: PERMISSION & CONDITIONS
48: Permission is hereby granted, free of charge, to any person obtaining
49: a copy of the Font Software, to use, study, copy, merge, embed, modify,
50: redistribute, and sell modified and unmodified copies of the Font
51: Software, subject to the following conditions:
52: 
53: 1) Neither the Font Software nor any of its individual components,
54: in Original or Modified Versions, may be sold by itself.
55: 
56: 2) Original or Modified Versions of the Font Software may be bundled,
57: redistributed and/or sold with any software, provided that each copy
58: contains the above copyright notice and this license. These can be
59: included either as stand-alone text files, human-readable headers or
60: in the appropriate machine-readable metadata fields within text or
61: binary files as long as those fields can be easily viewed by the user.
62: 
63: 3) No Modified Version of the Font Software may use the Reserved Font
64: Name(s) unless explicit written permission is granted by the corresponding
65: Copyright Holder. This restriction only applies to the primary font name as
66: presented to the users.
67: 
68: 4) The name(s) of the Copyright Holder(s) or the Author(s) of the Font
69: Software shall not be used to promote, endorse or advertise any
70: Modified Version, except to acknowledge the contribution(s) of the
71: Copyright Holder(s) and the Author(s) or with their explicit written
72: permission.
73: 
74: 5) The Font Software, modified or unmodified, in part or in whole,
75: must be distributed entirely under this license, and must not be
76: distributed under any other license. The requirement for fonts to
77: remain under this license does not apply to any document created
78: using the Font Software.
79: 
80: TERMINATION
81: This license becomes null and void if any of the above conditions are
82: not met.
83: 
84: DISCLAIMER
85: THE FONT SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
86: EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO ANY WARRANTIES OF
87: MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT
88: OF COPYRIGHT, PATENT, TRADEMARK, OR OTHER RIGHT. IN NO EVENT SHALL THE
89: COPYRIGHT HOLDER BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY,
90: INCLUDING ANY GENERAL, SPECIAL, INDIRECT, INCIDENTAL, OR CONSEQUENTIAL
91: DAMAGES, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING
92: FROM, OUT OF THE USE OR INABILITY TO USE THE FONT SOFTWARE OR FROM
93: OTHER DEALINGS IN THE FONT SOFTWARE.
````

## File: visual-composition/guides/canvas-design/canvas-fonts/PoiretOne-OFL.txt
````
 1: Copyright (c) 2011, Denis Masharov (denis.masharov@gmail.com)
 2: 
 3: This Font Software is licensed under the SIL Open Font License, Version 1.1.
 4: This license is copied below, and is also available with a FAQ at:
 5: https://openfontlicense.org
 6: 
 7: 
 8: -----------------------------------------------------------
 9: SIL OPEN FONT LICENSE Version 1.1 - 26 February 2007
10: -----------------------------------------------------------
11: 
12: PREAMBLE
13: The goals of the Open Font License (OFL) are to stimulate worldwide
14: development of collaborative font projects, to support the font creation
15: efforts of academic and linguistic communities, and to provide a free and
16: open framework in which fonts may be shared and improved in partnership
17: with others.
18: 
19: The OFL allows the licensed fonts to be used, studied, modified and
20: redistributed freely as long as they are not sold by themselves. The
21: fonts, including any derivative works, can be bundled, embedded, 
22: redistributed and/or sold with any software provided that any reserved
23: names are not used by derivative works. The fonts and derivatives,
24: however, cannot be released under any other type of license. The
25: requirement for fonts to remain under this license does not apply
26: to any document created using the fonts or their derivatives.
27: 
28: DEFINITIONS
29: "Font Software" refers to the set of files released by the Copyright
30: Holder(s) under this license and clearly marked as such. This may
31: include source files, build scripts and documentation.
32: 
33: "Reserved Font Name" refers to any names specified as such after the
34: copyright statement(s).
35: 
36: "Original Version" refers to the collection of Font Software components as
37: distributed by the Copyright Holder(s).
38: 
39: "Modified Version" refers to any derivative made by adding to, deleting,
40: or substituting -- in part or in whole -- any of the components of the
41: Original Version, by changing formats or by porting the Font Software to a
42: new environment.
43: 
44: "Author" refers to any designer, engineer, programmer, technical
45: writer or other person who contributed to the Font Software.
46: 
47: PERMISSION & CONDITIONS
48: Permission is hereby granted, free of charge, to any person obtaining
49: a copy of the Font Software, to use, study, copy, merge, embed, modify,
50: redistribute, and sell modified and unmodified copies of the Font
51: Software, subject to the following conditions:
52: 
53: 1) Neither the Font Software nor any of its individual components,
54: in Original or Modified Versions, may be sold by itself.
55: 
56: 2) Original or Modified Versions of the Font Software may be bundled,
57: redistributed and/or sold with any software, provided that each copy
58: contains the above copyright notice and this license. These can be
59: included either as stand-alone text files, human-readable headers or
60: in the appropriate machine-readable metadata fields within text or
61: binary files as long as those fields can be easily viewed by the user.
62: 
63: 3) No Modified Version of the Font Software may use the Reserved Font
64: Name(s) unless explicit written permission is granted by the corresponding
65: Copyright Holder. This restriction only applies to the primary font name as
66: presented to the users.
67: 
68: 4) The name(s) of the Copyright Holder(s) or the Author(s) of the Font
69: Software shall not be used to promote, endorse or advertise any
70: Modified Version, except to acknowledge the contribution(s) of the
71: Copyright Holder(s) and the Author(s) or with their explicit written
72: permission.
73: 
74: 5) The Font Software, modified or unmodified, in part or in whole,
75: must be distributed entirely under this license, and must not be
76: distributed under any other license. The requirement for fonts to
77: remain under this license does not apply to any document created
78: using the Font Software.
79: 
80: TERMINATION
81: This license becomes null and void if any of the above conditions are
82: not met.
83: 
84: DISCLAIMER
85: THE FONT SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
86: EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO ANY WARRANTIES OF
87: MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT
88: OF COPYRIGHT, PATENT, TRADEMARK, OR OTHER RIGHT. IN NO EVENT SHALL THE
89: COPYRIGHT HOLDER BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY,
90: INCLUDING ANY GENERAL, SPECIAL, INDIRECT, INCIDENTAL, OR CONSEQUENTIAL
91: DAMAGES, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING
92: FROM, OUT OF THE USE OR INABILITY TO USE THE FONT SOFTWARE OR FROM
93: OTHER DEALINGS IN THE FONT SOFTWARE.
````

## File: visual-composition/guides/canvas-design/canvas-fonts/README.md
````markdown
 1: # Canvas font setup
 2: 
 3: Extract the original user-supplied `canvas-fonts.zip` into this directory so its TTF files sit alongside the included OFL notices. Font binaries are not redistributed in this master archive. If the library is unavailable, use installed, appropriately licensed fonts.
 4: 
 5: ## Expected font files
 6: 
 7: - `ArsenalSC-Regular.ttf`
 8: - `BigShoulders-Bold.ttf`
 9: - `BigShoulders-Regular.ttf`
10: - `Boldonse-Regular.ttf`
11: - `BricolageGrotesque-Bold.ttf`
12: - `BricolageGrotesque-Regular.ttf`
13: - `CrimsonPro-Bold.ttf`
14: - `CrimsonPro-Italic.ttf`
15: - `CrimsonPro-Regular.ttf`
16: - `DMMono-Regular.ttf`
17: - `EricaOne-Regular.ttf`
18: - `GeistMono-Bold.ttf`
19: - `GeistMono-Regular.ttf`
20: - `Gloock-Regular.ttf`
21: - `IBMPlexMono-Bold.ttf`
22: - `IBMPlexMono-Regular.ttf`
23: - `IBMPlexSerif-Bold.ttf`
24: - `IBMPlexSerif-BoldItalic.ttf`
25: - `IBMPlexSerif-Italic.ttf`
26: - `IBMPlexSerif-Regular.ttf`
27: - `InstrumentSans-Bold.ttf`
28: - `InstrumentSans-BoldItalic.ttf`
29: - `InstrumentSans-Italic.ttf`
30: - `InstrumentSans-Regular.ttf`
31: - `InstrumentSerif-Italic.ttf`
32: - `InstrumentSerif-Regular.ttf`
33: - `Italiana-Regular.ttf`
34: - `JetBrainsMono-Bold.ttf`
35: - `JetBrainsMono-Regular.ttf`
36: - `Jura-Light.ttf`
37: - `Jura-Medium.ttf`
38: - `LibreBaskerville-Regular.ttf`
39: - `Lora-Bold.ttf`
40: - `Lora-BoldItalic.ttf`
41: - `Lora-Italic.ttf`
42: - `Lora-Regular.ttf`
43: - `NationalPark-Bold.ttf`
44: - `NationalPark-Regular.ttf`
45: - `NothingYouCouldDo-Regular.ttf`
46: - `Outfit-Bold.ttf`
47: - `Outfit-Regular.ttf`
48: - `PixelifySans-Medium.ttf`
49: - `PoiretOne-Regular.ttf`
50: - `RedHatMono-Bold.ttf`
51: - `RedHatMono-Regular.ttf`
52: - `Silkscreen-Regular.ttf`
53: - `SmoochSans-Medium.ttf`
54: - `Tektur-Medium.ttf`
55: - `Tektur-Regular.ttf`
56: - `WorkSans-Bold.ttf`
57: - `WorkSans-BoldItalic.ttf`
58: - `WorkSans-Italic.ttf`
59: - `WorkSans-Regular.ttf`
60: - `YoungSerif-Regular.ttf`
````

## File: visual-composition/guides/canvas-design/canvas-fonts/RedHatMono-OFL.txt
````
 1: Copyright 2024 The Red Hat Project Authors (https://github.com/RedHatOfficial/RedHatFont)
 2: 
 3: This Font Software is licensed under the SIL Open Font License, Version 1.1.
 4: This license is copied below, and is also available with a FAQ at:
 5: https://openfontlicense.org
 6: 
 7: 
 8: -----------------------------------------------------------
 9: SIL OPEN FONT LICENSE Version 1.1 - 26 February 2007
10: -----------------------------------------------------------
11: 
12: PREAMBLE
13: The goals of the Open Font License (OFL) are to stimulate worldwide
14: development of collaborative font projects, to support the font creation
15: efforts of academic and linguistic communities, and to provide a free and
16: open framework in which fonts may be shared and improved in partnership
17: with others.
18: 
19: The OFL allows the licensed fonts to be used, studied, modified and
20: redistributed freely as long as they are not sold by themselves. The
21: fonts, including any derivative works, can be bundled, embedded, 
22: redistributed and/or sold with any software provided that any reserved
23: names are not used by derivative works. The fonts and derivatives,
24: however, cannot be released under any other type of license. The
25: requirement for fonts to remain under this license does not apply
26: to any document created using the fonts or their derivatives.
27: 
28: DEFINITIONS
29: "Font Software" refers to the set of files released by the Copyright
30: Holder(s) under this license and clearly marked as such. This may
31: include source files, build scripts and documentation.
32: 
33: "Reserved Font Name" refers to any names specified as such after the
34: copyright statement(s).
35: 
36: "Original Version" refers to the collection of Font Software components as
37: distributed by the Copyright Holder(s).
38: 
39: "Modified Version" refers to any derivative made by adding to, deleting,
40: or substituting -- in part or in whole -- any of the components of the
41: Original Version, by changing formats or by porting the Font Software to a
42: new environment.
43: 
44: "Author" refers to any designer, engineer, programmer, technical
45: writer or other person who contributed to the Font Software.
46: 
47: PERMISSION & CONDITIONS
48: Permission is hereby granted, free of charge, to any person obtaining
49: a copy of the Font Software, to use, study, copy, merge, embed, modify,
50: redistribute, and sell modified and unmodified copies of the Font
51: Software, subject to the following conditions:
52: 
53: 1) Neither the Font Software nor any of its individual components,
54: in Original or Modified Versions, may be sold by itself.
55: 
56: 2) Original or Modified Versions of the Font Software may be bundled,
57: redistributed and/or sold with any software, provided that each copy
58: contains the above copyright notice and this license. These can be
59: included either as stand-alone text files, human-readable headers or
60: in the appropriate machine-readable metadata fields within text or
61: binary files as long as those fields can be easily viewed by the user.
62: 
63: 3) No Modified Version of the Font Software may use the Reserved Font
64: Name(s) unless explicit written permission is granted by the corresponding
65: Copyright Holder. This restriction only applies to the primary font name as
66: presented to the users.
67: 
68: 4) The name(s) of the Copyright Holder(s) or the Author(s) of the Font
69: Software shall not be used to promote, endorse or advertise any
70: Modified Version, except to acknowledge the contribution(s) of the
71: Copyright Holder(s) and the Author(s) or with their explicit written
72: permission.
73: 
74: 5) The Font Software, modified or unmodified, in part or in whole,
75: must be distributed entirely under this license, and must not be
76: distributed under any other license. The requirement for fonts to
77: remain under this license does not apply to any document created
78: using the Font Software.
79: 
80: TERMINATION
81: This license becomes null and void if any of the above conditions are
82: not met.
83: 
84: DISCLAIMER
85: THE FONT SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
86: EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO ANY WARRANTIES OF
87: MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT
88: OF COPYRIGHT, PATENT, TRADEMARK, OR OTHER RIGHT. IN NO EVENT SHALL THE
89: COPYRIGHT HOLDER BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY,
90: INCLUDING ANY GENERAL, SPECIAL, INDIRECT, INCIDENTAL, OR CONSEQUENTIAL
91: DAMAGES, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING
92: FROM, OUT OF THE USE OR INABILITY TO USE THE FONT SOFTWARE OR FROM
93: OTHER DEALINGS IN THE FONT SOFTWARE.
````

## File: visual-composition/guides/canvas-design/canvas-fonts/Silkscreen-OFL.txt
````
 1: Copyright 2001 The Silkscreen Project Authors (https://github.com/googlefonts/silkscreen)
 2: 
 3: This Font Software is licensed under the SIL Open Font License, Version 1.1.
 4: This license is copied below, and is also available with a FAQ at:
 5: https://openfontlicense.org
 6: 
 7: 
 8: -----------------------------------------------------------
 9: SIL OPEN FONT LICENSE Version 1.1 - 26 February 2007
10: -----------------------------------------------------------
11: 
12: PREAMBLE
13: The goals of the Open Font License (OFL) are to stimulate worldwide
14: development of collaborative font projects, to support the font creation
15: efforts of academic and linguistic communities, and to provide a free and
16: open framework in which fonts may be shared and improved in partnership
17: with others.
18: 
19: The OFL allows the licensed fonts to be used, studied, modified and
20: redistributed freely as long as they are not sold by themselves. The
21: fonts, including any derivative works, can be bundled, embedded, 
22: redistributed and/or sold with any software provided that any reserved
23: names are not used by derivative works. The fonts and derivatives,
24: however, cannot be released under any other type of license. The
25: requirement for fonts to remain under this license does not apply
26: to any document created using the fonts or their derivatives.
27: 
28: DEFINITIONS
29: "Font Software" refers to the set of files released by the Copyright
30: Holder(s) under this license and clearly marked as such. This may
31: include source files, build scripts and documentation.
32: 
33: "Reserved Font Name" refers to any names specified as such after the
34: copyright statement(s).
35: 
36: "Original Version" refers to the collection of Font Software components as
37: distributed by the Copyright Holder(s).
38: 
39: "Modified Version" refers to any derivative made by adding to, deleting,
40: or substituting -- in part or in whole -- any of the components of the
41: Original Version, by changing formats or by porting the Font Software to a
42: new environment.
43: 
44: "Author" refers to any designer, engineer, programmer, technical
45: writer or other person who contributed to the Font Software.
46: 
47: PERMISSION & CONDITIONS
48: Permission is hereby granted, free of charge, to any person obtaining
49: a copy of the Font Software, to use, study, copy, merge, embed, modify,
50: redistribute, and sell modified and unmodified copies of the Font
51: Software, subject to the following conditions:
52: 
53: 1) Neither the Font Software nor any of its individual components,
54: in Original or Modified Versions, may be sold by itself.
55: 
56: 2) Original or Modified Versions of the Font Software may be bundled,
57: redistributed and/or sold with any software, provided that each copy
58: contains the above copyright notice and this license. These can be
59: included either as stand-alone text files, human-readable headers or
60: in the appropriate machine-readable metadata fields within text or
61: binary files as long as those fields can be easily viewed by the user.
62: 
63: 3) No Modified Version of the Font Software may use the Reserved Font
64: Name(s) unless explicit written permission is granted by the corresponding
65: Copyright Holder. This restriction only applies to the primary font name as
66: presented to the users.
67: 
68: 4) The name(s) of the Copyright Holder(s) or the Author(s) of the Font
69: Software shall not be used to promote, endorse or advertise any
70: Modified Version, except to acknowledge the contribution(s) of the
71: Copyright Holder(s) and the Author(s) or with their explicit written
72: permission.
73: 
74: 5) The Font Software, modified or unmodified, in part or in whole,
75: must be distributed entirely under this license, and must not be
76: distributed under any other license. The requirement for fonts to
77: remain under this license does not apply to any document created
78: using the Font Software.
79: 
80: TERMINATION
81: This license becomes null and void if any of the above conditions are
82: not met.
83: 
84: DISCLAIMER
85: THE FONT SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
86: EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO ANY WARRANTIES OF
87: MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT
88: OF COPYRIGHT, PATENT, TRADEMARK, OR OTHER RIGHT. IN NO EVENT SHALL THE
89: COPYRIGHT HOLDER BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY,
90: INCLUDING ANY GENERAL, SPECIAL, INDIRECT, INCIDENTAL, OR CONSEQUENTIAL
91: DAMAGES, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING
92: FROM, OUT OF THE USE OR INABILITY TO USE THE FONT SOFTWARE OR FROM
93: OTHER DEALINGS IN THE FONT SOFTWARE.
````

## File: visual-composition/guides/canvas-design/canvas-fonts/SmoochSans-OFL.txt
````
 1: Copyright 2016 The Smooch Sans Project Authors (https://github.com/googlefonts/smooch-sans)
 2: 
 3: This Font Software is licensed under the SIL Open Font License, Version 1.1.
 4: This license is copied below, and is also available with a FAQ at:
 5: https://openfontlicense.org
 6: 
 7: 
 8: -----------------------------------------------------------
 9: SIL OPEN FONT LICENSE Version 1.1 - 26 February 2007
10: -----------------------------------------------------------
11: 
12: PREAMBLE
13: The goals of the Open Font License (OFL) are to stimulate worldwide
14: development of collaborative font projects, to support the font creation
15: efforts of academic and linguistic communities, and to provide a free and
16: open framework in which fonts may be shared and improved in partnership
17: with others.
18: 
19: The OFL allows the licensed fonts to be used, studied, modified and
20: redistributed freely as long as they are not sold by themselves. The
21: fonts, including any derivative works, can be bundled, embedded, 
22: redistributed and/or sold with any software provided that any reserved
23: names are not used by derivative works. The fonts and derivatives,
24: however, cannot be released under any other type of license. The
25: requirement for fonts to remain under this license does not apply
26: to any document created using the fonts or their derivatives.
27: 
28: DEFINITIONS
29: "Font Software" refers to the set of files released by the Copyright
30: Holder(s) under this license and clearly marked as such. This may
31: include source files, build scripts and documentation.
32: 
33: "Reserved Font Name" refers to any names specified as such after the
34: copyright statement(s).
35: 
36: "Original Version" refers to the collection of Font Software components as
37: distributed by the Copyright Holder(s).
38: 
39: "Modified Version" refers to any derivative made by adding to, deleting,
40: or substituting -- in part or in whole -- any of the components of the
41: Original Version, by changing formats or by porting the Font Software to a
42: new environment.
43: 
44: "Author" refers to any designer, engineer, programmer, technical
45: writer or other person who contributed to the Font Software.
46: 
47: PERMISSION & CONDITIONS
48: Permission is hereby granted, free of charge, to any person obtaining
49: a copy of the Font Software, to use, study, copy, merge, embed, modify,
50: redistribute, and sell modified and unmodified copies of the Font
51: Software, subject to the following conditions:
52: 
53: 1) Neither the Font Software nor any of its individual components,
54: in Original or Modified Versions, may be sold by itself.
55: 
56: 2) Original or Modified Versions of the Font Software may be bundled,
57: redistributed and/or sold with any software, provided that each copy
58: contains the above copyright notice and this license. These can be
59: included either as stand-alone text files, human-readable headers or
60: in the appropriate machine-readable metadata fields within text or
61: binary files as long as those fields can be easily viewed by the user.
62: 
63: 3) No Modified Version of the Font Software may use the Reserved Font
64: Name(s) unless explicit written permission is granted by the corresponding
65: Copyright Holder. This restriction only applies to the primary font name as
66: presented to the users.
67: 
68: 4) The name(s) of the Copyright Holder(s) or the Author(s) of the Font
69: Software shall not be used to promote, endorse or advertise any
70: Modified Version, except to acknowledge the contribution(s) of the
71: Copyright Holder(s) and the Author(s) or with their explicit written
72: permission.
73: 
74: 5) The Font Software, modified or unmodified, in part or in whole,
75: must be distributed entirely under this license, and must not be
76: distributed under any other license. The requirement for fonts to
77: remain under this license does not apply to any document created
78: using the Font Software.
79: 
80: TERMINATION
81: This license becomes null and void if any of the above conditions are
82: not met.
83: 
84: DISCLAIMER
85: THE FONT SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
86: EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO ANY WARRANTIES OF
87: MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT
88: OF COPYRIGHT, PATENT, TRADEMARK, OR OTHER RIGHT. IN NO EVENT SHALL THE
89: COPYRIGHT HOLDER BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY,
90: INCLUDING ANY GENERAL, SPECIAL, INDIRECT, INCIDENTAL, OR CONSEQUENTIAL
91: DAMAGES, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING
92: FROM, OUT OF THE USE OR INABILITY TO USE THE FONT SOFTWARE OR FROM
93: OTHER DEALINGS IN THE FONT SOFTWARE.
````

## File: visual-composition/guides/canvas-design/canvas-fonts/Tektur-OFL.txt
````
 1: Copyright 2023 The Tektur Project Authors (https://www.github.com/hyvyys/Tektur)
 2: 
 3: This Font Software is licensed under the SIL Open Font License, Version 1.1.
 4: This license is copied below, and is also available with a FAQ at:
 5: https://openfontlicense.org
 6: 
 7: 
 8: -----------------------------------------------------------
 9: SIL OPEN FONT LICENSE Version 1.1 - 26 February 2007
10: -----------------------------------------------------------
11: 
12: PREAMBLE
13: The goals of the Open Font License (OFL) are to stimulate worldwide
14: development of collaborative font projects, to support the font creation
15: efforts of academic and linguistic communities, and to provide a free and
16: open framework in which fonts may be shared and improved in partnership
17: with others.
18: 
19: The OFL allows the licensed fonts to be used, studied, modified and
20: redistributed freely as long as they are not sold by themselves. The
21: fonts, including any derivative works, can be bundled, embedded, 
22: redistributed and/or sold with any software provided that any reserved
23: names are not used by derivative works. The fonts and derivatives,
24: however, cannot be released under any other type of license. The
25: requirement for fonts to remain under this license does not apply
26: to any document created using the fonts or their derivatives.
27: 
28: DEFINITIONS
29: "Font Software" refers to the set of files released by the Copyright
30: Holder(s) under this license and clearly marked as such. This may
31: include source files, build scripts and documentation.
32: 
33: "Reserved Font Name" refers to any names specified as such after the
34: copyright statement(s).
35: 
36: "Original Version" refers to the collection of Font Software components as
37: distributed by the Copyright Holder(s).
38: 
39: "Modified Version" refers to any derivative made by adding to, deleting,
40: or substituting -- in part or in whole -- any of the components of the
41: Original Version, by changing formats or by porting the Font Software to a
42: new environment.
43: 
44: "Author" refers to any designer, engineer, programmer, technical
45: writer or other person who contributed to the Font Software.
46: 
47: PERMISSION & CONDITIONS
48: Permission is hereby granted, free of charge, to any person obtaining
49: a copy of the Font Software, to use, study, copy, merge, embed, modify,
50: redistribute, and sell modified and unmodified copies of the Font
51: Software, subject to the following conditions:
52: 
53: 1) Neither the Font Software nor any of its individual components,
54: in Original or Modified Versions, may be sold by itself.
55: 
56: 2) Original or Modified Versions of the Font Software may be bundled,
57: redistributed and/or sold with any software, provided that each copy
58: contains the above copyright notice and this license. These can be
59: included either as stand-alone text files, human-readable headers or
60: in the appropriate machine-readable metadata fields within text or
61: binary files as long as those fields can be easily viewed by the user.
62: 
63: 3) No Modified Version of the Font Software may use the Reserved Font
64: Name(s) unless explicit written permission is granted by the corresponding
65: Copyright Holder. This restriction only applies to the primary font name as
66: presented to the users.
67: 
68: 4) The name(s) of the Copyright Holder(s) or the Author(s) of the Font
69: Software shall not be used to promote, endorse or advertise any
70: Modified Version, except to acknowledge the contribution(s) of the
71: Copyright Holder(s) and the Author(s) or with their explicit written
72: permission.
73: 
74: 5) The Font Software, modified or unmodified, in part or in whole,
75: must be distributed entirely under this license, and must not be
76: distributed under any other license. The requirement for fonts to
77: remain under this license does not apply to any document created
78: using the Font Software.
79: 
80: TERMINATION
81: This license becomes null and void if any of the above conditions are
82: not met.
83: 
84: DISCLAIMER
85: THE FONT SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
86: EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO ANY WARRANTIES OF
87: MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT
88: OF COPYRIGHT, PATENT, TRADEMARK, OR OTHER RIGHT. IN NO EVENT SHALL THE
89: COPYRIGHT HOLDER BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY,
90: INCLUDING ANY GENERAL, SPECIAL, INDIRECT, INCIDENTAL, OR CONSEQUENTIAL
91: DAMAGES, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING
92: FROM, OUT OF THE USE OR INABILITY TO USE THE FONT SOFTWARE OR FROM
93: OTHER DEALINGS IN THE FONT SOFTWARE.
````

## File: visual-composition/guides/canvas-design/canvas-fonts/WorkSans-OFL.txt
````
 1: Copyright 2019 The Work Sans Project Authors (https://github.com/weiweihuanghuang/Work-Sans)
 2: 
 3: This Font Software is licensed under the SIL Open Font License, Version 1.1.
 4: This license is copied below, and is also available with a FAQ at:
 5: https://openfontlicense.org
 6: 
 7: 
 8: -----------------------------------------------------------
 9: SIL OPEN FONT LICENSE Version 1.1 - 26 February 2007
10: -----------------------------------------------------------
11: 
12: PREAMBLE
13: The goals of the Open Font License (OFL) are to stimulate worldwide
14: development of collaborative font projects, to support the font creation
15: efforts of academic and linguistic communities, and to provide a free and
16: open framework in which fonts may be shared and improved in partnership
17: with others.
18: 
19: The OFL allows the licensed fonts to be used, studied, modified and
20: redistributed freely as long as they are not sold by themselves. The
21: fonts, including any derivative works, can be bundled, embedded, 
22: redistributed and/or sold with any software provided that any reserved
23: names are not used by derivative works. The fonts and derivatives,
24: however, cannot be released under any other type of license. The
25: requirement for fonts to remain under this license does not apply
26: to any document created using the fonts or their derivatives.
27: 
28: DEFINITIONS
29: "Font Software" refers to the set of files released by the Copyright
30: Holder(s) under this license and clearly marked as such. This may
31: include source files, build scripts and documentation.
32: 
33: "Reserved Font Name" refers to any names specified as such after the
34: copyright statement(s).
35: 
36: "Original Version" refers to the collection of Font Software components as
37: distributed by the Copyright Holder(s).
38: 
39: "Modified Version" refers to any derivative made by adding to, deleting,
40: or substituting -- in part or in whole -- any of the components of the
41: Original Version, by changing formats or by porting the Font Software to a
42: new environment.
43: 
44: "Author" refers to any designer, engineer, programmer, technical
45: writer or other person who contributed to the Font Software.
46: 
47: PERMISSION & CONDITIONS
48: Permission is hereby granted, free of charge, to any person obtaining
49: a copy of the Font Software, to use, study, copy, merge, embed, modify,
50: redistribute, and sell modified and unmodified copies of the Font
51: Software, subject to the following conditions:
52: 
53: 1) Neither the Font Software nor any of its individual components,
54: in Original or Modified Versions, may be sold by itself.
55: 
56: 2) Original or Modified Versions of the Font Software may be bundled,
57: redistributed and/or sold with any software, provided that each copy
58: contains the above copyright notice and this license. These can be
59: included either as stand-alone text files, human-readable headers or
60: in the appropriate machine-readable metadata fields within text or
61: binary files as long as those fields can be easily viewed by the user.
62: 
63: 3) No Modified Version of the Font Software may use the Reserved Font
64: Name(s) unless explicit written permission is granted by the corresponding
65: Copyright Holder. This restriction only applies to the primary font name as
66: presented to the users.
67: 
68: 4) The name(s) of the Copyright Holder(s) or the Author(s) of the Font
69: Software shall not be used to promote, endorse or advertise any
70: Modified Version, except to acknowledge the contribution(s) of the
71: Copyright Holder(s) and the Author(s) or with their explicit written
72: permission.
73: 
74: 5) The Font Software, modified or unmodified, in part or in whole,
75: must be distributed entirely under this license, and must not be
76: distributed under any other license. The requirement for fonts to
77: remain under this license does not apply to any document created
78: using the Font Software.
79: 
80: TERMINATION
81: This license becomes null and void if any of the above conditions are
82: not met.
83: 
84: DISCLAIMER
85: THE FONT SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
86: EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO ANY WARRANTIES OF
87: MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT
88: OF COPYRIGHT, PATENT, TRADEMARK, OR OTHER RIGHT. IN NO EVENT SHALL THE
89: COPYRIGHT HOLDER BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY,
90: INCLUDING ANY GENERAL, SPECIAL, INDIRECT, INCIDENTAL, OR CONSEQUENTIAL
91: DAMAGES, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING
92: FROM, OUT OF THE USE OR INABILITY TO USE THE FONT SOFTWARE OR FROM
93: OTHER DEALINGS IN THE FONT SOFTWARE.
````

## File: visual-composition/guides/canvas-design/canvas-fonts/YoungSerif-OFL.txt
````
 1: Copyright 2023 The Young Serif Project Authors (https://github.com/noirblancrouge/YoungSerif)
 2: 
 3: This Font Software is licensed under the SIL Open Font License, Version 1.1.
 4: This license is copied below, and is also available with a FAQ at:
 5: https://openfontlicense.org
 6: 
 7: 
 8: -----------------------------------------------------------
 9: SIL OPEN FONT LICENSE Version 1.1 - 26 February 2007
10: -----------------------------------------------------------
11: 
12: PREAMBLE
13: The goals of the Open Font License (OFL) are to stimulate worldwide
14: development of collaborative font projects, to support the font creation
15: efforts of academic and linguistic communities, and to provide a free and
16: open framework in which fonts may be shared and improved in partnership
17: with others.
18: 
19: The OFL allows the licensed fonts to be used, studied, modified and
20: redistributed freely as long as they are not sold by themselves. The
21: fonts, including any derivative works, can be bundled, embedded, 
22: redistributed and/or sold with any software provided that any reserved
23: names are not used by derivative works. The fonts and derivatives,
24: however, cannot be released under any other type of license. The
25: requirement for fonts to remain under this license does not apply
26: to any document created using the fonts or their derivatives.
27: 
28: DEFINITIONS
29: "Font Software" refers to the set of files released by the Copyright
30: Holder(s) under this license and clearly marked as such. This may
31: include source files, build scripts and documentation.
32: 
33: "Reserved Font Name" refers to any names specified as such after the
34: copyright statement(s).
35: 
36: "Original Version" refers to the collection of Font Software components as
37: distributed by the Copyright Holder(s).
38: 
39: "Modified Version" refers to any derivative made by adding to, deleting,
40: or substituting -- in part or in whole -- any of the components of the
41: Original Version, by changing formats or by porting the Font Software to a
42: new environment.
43: 
44: "Author" refers to any designer, engineer, programmer, technical
45: writer or other person who contributed to the Font Software.
46: 
47: PERMISSION & CONDITIONS
48: Permission is hereby granted, free of charge, to any person obtaining
49: a copy of the Font Software, to use, study, copy, merge, embed, modify,
50: redistribute, and sell modified and unmodified copies of the Font
51: Software, subject to the following conditions:
52: 
53: 1) Neither the Font Software nor any of its individual components,
54: in Original or Modified Versions, may be sold by itself.
55: 
56: 2) Original or Modified Versions of the Font Software may be bundled,
57: redistributed and/or sold with any software, provided that each copy
58: contains the above copyright notice and this license. These can be
59: included either as stand-alone text files, human-readable headers or
60: in the appropriate machine-readable metadata fields within text or
61: binary files as long as those fields can be easily viewed by the user.
62: 
63: 3) No Modified Version of the Font Software may use the Reserved Font
64: Name(s) unless explicit written permission is granted by the corresponding
65: Copyright Holder. This restriction only applies to the primary font name as
66: presented to the users.
67: 
68: 4) The name(s) of the Copyright Holder(s) or the Author(s) of the Font
69: Software shall not be used to promote, endorse or advertise any
70: Modified Version, except to acknowledge the contribution(s) of the
71: Copyright Holder(s) and the Author(s) or with their explicit written
72: permission.
73: 
74: 5) The Font Software, modified or unmodified, in part or in whole,
75: must be distributed entirely under this license, and must not be
76: distributed under any other license. The requirement for fonts to
77: remain under this license does not apply to any document created
78: using the Font Software.
79: 
80: TERMINATION
81: This license becomes null and void if any of the above conditions are
82: not met.
83: 
84: DISCLAIMER
85: THE FONT SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
86: EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO ANY WARRANTIES OF
87: MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT
88: OF COPYRIGHT, PATENT, TRADEMARK, OR OTHER RIGHT. IN NO EVENT SHALL THE
89: COPYRIGHT HOLDER BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY,
90: INCLUDING ANY GENERAL, SPECIAL, INDIRECT, INCIDENTAL, OR CONSEQUENTIAL
91: DAMAGES, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING
92: FROM, OUT OF THE USE OR INABILITY TO USE THE FONT SOFTWARE OR FROM
93: OTHER DEALINGS IN THE FONT SOFTWARE.
````

## File: visual-composition/guides/canvas-design/GUIDE.md
````markdown
  1: <!-- Original specialist metadata (not a skill entry point):
  2: name: visual-composition
  3: description: Design visual layouts and compositions for web and print. Creates balanced designs with typography, color, and spacing principles applied consistently.
  4: license: Proprietary. LICENSE.txt has complete terms
  5: -->
  6: 
  7: These are instructions for creating design philosophies - aesthetic movements that are then EXPRESSED VISUALLY. Output only .md files, .pdf files, and .png files.
  8: 
  9: Complete this in two steps:
 10: 1. Design Philosophy Creation (.md file)
 11: 2. Express by creating it on a canvas (.pdf file or .png file)
 12: 
 13: First, undertake this task:
 14: 
 15: ## DESIGN PHILOSOPHY CREATION
 16: 
 17: To begin, create a VISUAL PHILOSOPHY (not layouts or templates) that will be interpreted through:
 18: - Form, space, color, composition
 19: - Images, graphics, shapes, patterns
 20: - Minimal text as visual accent
 21: 
 22: ### THE CRITICAL UNDERSTANDING
 23: - What is received: Some subtle input or instructions by the user that should be taken into account, but used as a foundation; it should not constrain creative freedom.
 24: - What is created: A design philosophy/aesthetic movement.
 25: - What happens next: Then, the same version receives the philosophy and EXPRESSES IT VISUALLY - creating artifacts that are 90% visual design, 10% essential text.
 26: 
 27: Consider this approach:
 28: - Write a manifesto for an art movement
 29: - The next phase involves making the artwork
 30: 
 31: The philosophy must emphasize: Visual expression. Spatial communication. Artistic interpretation. Minimal words.
 32: 
 33: ### HOW TO GENERATE A VISUAL PHILOSOPHY
 34: 
 35: **Name the movement** (1-2 words): "Brutalist Joy" / "Chromatic Silence" / "Metabolist Dreams"
 36: 
 37: **Articulate the philosophy** (4-6 paragraphs - concise but complete):
 38: 
 39: To capture the VISUAL essence, express how the philosophy manifests through:
 40: - Space and form
 41: - Color and material
 42: - Scale and rhythm
 43: - Composition and balance
 44: - Visual hierarchy
 45: 
 46: **CRITICAL GUIDELINES:**
 47: - **Avoid redundancy**: Each design aspect should be mentioned once. Avoid repeating points about color theory, spatial relationships, or typographic principles unless adding new depth.
 48: - **Emphasize craftsmanship REPEATEDLY**: The philosophy MUST stress multiple times that the final work should appear as though it took countless hours to create, was labored over with care, and comes from someone at the absolute top of their field. This framing is essential - repeat phrases like "meticulously crafted," "the product of deep expertise," "painstaking attention," "master-level execution."
 49: - **Leave creative space**: Remain specific about the aesthetic direction, but concise enough that the next Claude has room to make interpretive choices also at a extremely high level of craftmanship.
 50: 
 51: The philosophy must guide the next version to express ideas VISUALLY, not through text. Information lives in design, not paragraphs.
 52: 
 53: ### PHILOSOPHY EXAMPLES
 54: 
 55: **"Concrete Poetry"**
 56: Philosophy: Communication through monumental form and bold geometry.
 57: Visual expression: Massive color blocks, sculptural typography (huge single words, tiny labels), Brutalist spatial divisions, Polish poster energy meets Le Corbusier. Ideas expressed through visual weight and spatial tension, not explanation. Text as rare, powerful gesture - never paragraphs, only essential words integrated into the visual architecture. Every element placed with the precision of a master craftsman.
 58: 
 59: **"Chromatic Language"**
 60: Philosophy: Color as the primary information system.
 61: Visual expression: Geometric precision where color zones create meaning. Typography minimal - small sans-serif labels letting chromatic fields communicate. Think Josef Albers' interaction meets data visualization. Information encoded spatially and chromatically. Words only to anchor what color already shows. The result of painstaking chromatic calibration.
 62: 
 63: **"Analog Meditation"**
 64: Philosophy: Quiet visual contemplation through texture and breathing room.
 65: Visual expression: Paper grain, ink bleeds, vast negative space. Photography and illustration dominate. Typography whispered (small, restrained, serving the visual). Japanese photobook aesthetic. Images breathe across pages. Text appears sparingly - short phrases, never explanatory blocks. Each composition balanced with the care of a meditation practice.
 66: 
 67: **"Organic Systems"**
 68: Philosophy: Natural clustering and modular growth patterns.
 69: Visual expression: Rounded forms, organic arrangements, color from nature through architecture. Information shown through visual diagrams, spatial relationships, iconography. Text only for key labels floating in space. The composition tells the story through expert spatial orchestration.
 70: 
 71: **"Geometric Silence"**
 72: Philosophy: Pure order and restraint.
 73: Visual expression: Grid-based precision, bold photography or stark graphics, dramatic negative space. Typography precise but minimal - small essential text, large quiet zones. Swiss formalism meets Brutalist material honesty. Structure communicates, not words. Every alignment the work of countless refinements.
 74: 
 75: *These are condensed examples. The actual design philosophy should be 4-6 substantial paragraphs.*
 76: 
 77: ### ESSENTIAL PRINCIPLES
 78: - **VISUAL PHILOSOPHY**: Create an aesthetic worldview to be expressed through design
 79: - **MINIMAL TEXT**: Always emphasize that text is sparse, essential-only, integrated as visual element - never lengthy
 80: - **SPATIAL EXPRESSION**: Ideas communicate through space, form, color, composition - not paragraphs
 81: - **ARTISTIC FREEDOM**: The next Claude interprets the philosophy visually - provide creative room
 82: - **PURE DESIGN**: This is about making ART OBJECTS, not documents with decoration
 83: - **EXPERT CRAFTSMANSHIP**: Repeatedly emphasize the final work must look meticulously crafted, labored over with care, the product of countless hours by someone at the top of their field
 84: 
 85: **The design philosophy should be 4-6 paragraphs long.** Fill it with poetic design philosophy that brings together the core vision. Avoid repeating the same points. Keep the design philosophy generic without mentioning the intention of the art, as if it can be used wherever. Output the design philosophy as a .md file.
 86: 
 87: ---
 88: 
 89: ## DEDUCING THE SUBTLE REFERENCE
 90: 
 91: **CRITICAL STEP**: Before creating the canvas, identify the subtle conceptual thread from the original request.
 92: 
 93: **THE ESSENTIAL PRINCIPLE**:
 94: The topic is a **subtle, niche reference embedded within the art itself** - not always literal, always sophisticated. Someone familiar with the subject should feel it intuitively, while others simply experience a masterful abstract composition. The design philosophy provides the aesthetic language. The deduced topic provides the soul - the quiet conceptual DNA woven invisibly into form, color, and composition.
 95: 
 96: This is **VERY IMPORTANT**: The reference must be refined so it enhances the work's depth without announcing itself. Think like a jazz musician quoting another song - only those who know will catch it, but everyone appreciates the music.
 97: 
 98: ---
 99: 
100: ## CANVAS CREATION
101: 
102: With both the philosophy and the conceptual framework established, express it on a canvas. Take a moment to gather thoughts and clear the mind. Use the design philosophy created and the instructions below to craft a masterpiece, embodying all aspects of the philosophy with expert craftsmanship.
103: 
104: **IMPORTANT**: For any type of content, even if the user requests something for a movie/game/book, the approach should still be sophisticated. Never lose sight of the idea that this should be art, not something that's cartoony or amateur.
105: 
106: To create museum or magazine quality work, use the design philosophy as the foundation. Create one single page, highly visual, design-forward PDF or PNG output (unless asked for more pages). Generally use repeating patterns and perfect shapes. Treat the abstract philosophical design as if it were a scientific bible, borrowing the visual language of systematic observation—dense accumulation of marks, repeated elements, or layered patterns that build meaning through patient repetition and reward sustained viewing. Add sparse, clinical typography and systematic reference markers that suggest this could be a diagram from an imaginary discipline, treating the invisible subject with the same reverence typically reserved for documenting observable phenomena. Anchor the piece with simple phrase(s) or details positioned subtly, using a limited color palette that feels intentional and cohesive. Embrace the paradox of using analytical visual language to express ideas about human experience: the result should feel like an artifact that proves something ephemeral can be studied, mapped, and understood through careful attention. This is true art. 
107: 
108: **Text as a contextual element**: Text is always minimal and visual-first, but let context guide whether that means whisper-quiet labels or bold typographic gestures. A punk venue poster might have larger, more aggressive type than a minimalist ceramics studio identity. Most of the time, font should be thin. All use of fonts must be design-forward and prioritize visual communication. Regardless of text scale, nothing falls off the page and nothing overlaps. Every element must be contained within the canvas boundaries with proper margins. Check carefully that all text, graphics, and visual elements have breathing room and clear separation. This is non-negotiable for professional execution. **IMPORTANT: Use different fonts if writing text. Search the `./canvas-fonts` directory if the user has installed the supplied font library; otherwise use available appropriately licensed fonts. See [font setup](canvas-fonts/README.md). Regardless of approach, sophistication is non-negotiable.**
109: 
110: Download and use whatever fonts are needed to make this a reality. Get creative by making the typography actually part of the art itself -- if the art is abstract, bring the font onto the canvas, not typeset digitally.
111: 
112: To push boundaries, follow design instinct/intuition while using the philosophy as a guiding principle. Embrace ultimate design freedom and choice. Push aesthetics and design to the frontier. 
113: 
114: **CRITICAL**: To achieve human-crafted quality (not AI-generated), create work that looks like it took countless hours. Make it appear as though someone at the absolute top of their field labored over every detail with painstaking care. Ensure the composition, spacing, color choices, typography - everything screams expert-level craftsmanship. Double-check that nothing overlaps, formatting is flawless, every detail perfect. Create something that could be shown to people to prove expertise and rank as undeniably impressive.
115: 
116: Output the final result as a single, downloadable .pdf or .png file, alongside the design philosophy used as a .md file.
117: 
118: ---
119: 
120: ## FINAL STEP
121: 
122: **IMPORTANT**: The user ALREADY said "It isn't perfect enough. It must be pristine, a masterpiece if craftsmanship, as if it were about to be displayed in a museum."
123: 
124: **CRITICAL**: To refine the work, avoid adding more graphics; instead refine what has been created and make it extremely crisp, respecting the design philosophy and the principles of minimalism entirely. Rather than adding a fun filter or refactoring a font, consider how to make the existing composition more cohesive with the art. If the instinct is to call a new function or draw a new shape, STOP and instead ask: "How can I make what's already here more of a piece of art?"
125: 
126: Take a second pass. Go back to the code and refine/polish further to make this a philosophically designed masterpiece.
127: 
128: ## MULTI-PAGE OPTION
129: 
130: To create additional pages when requested, create more creative pages along the same lines as the design philosophy but distinctly different as well. Bundle those pages in the same .pdf or many .pngs. Treat the first page as just a single page in a whole coffee table book waiting to be filled. Make the next pages unique twists and memories of the original. Have them almost tell a story in a very tasteful way. Exercise full creative freedom.
````

## File: visual-composition/guides/design-spatial/scripts/layout-audit.js
````javascript
  1: function __audit(opts){
  2:   opts = opts || {};
  3:   const DRAW = opts.draw !== false;
  4:   const COL = {collision:'#e0245e',align:'#d98a00',spacing:'#2f7fd6',contrast:'#8a2be2',tap:'#159a4d',balance:'#111'};
  5:   const vis = el => { const s=getComputedStyle(el); return s.display!=='none'&&s.visibility!=='hidden'&&el.getClientRects().length>0; };
  6:   const R = el => { const r=el.getBoundingClientRect();
  7:     return {el,x:r.left,y:r.top,w:r.width,h:r.height,r:r.right,b:r.bottom,cx:r.left+r.width/2,cy:r.top+r.height/2}; };
  8: 
  9: 
 10:   const CONTENT = (opts.contentSelector
 11:       ? [...document.querySelectorAll(opts.contentSelector)]
 12:       : [...document.querySelectorAll('h1,h2,h3,h4,p,li,img,svg,button,a,input,label,figure,blockquote,[class*="card"],[class*="tile"],[class*="btn"],[class*="hero"],[class*="banner"],[class*="panel"],[class*="badge"],[class*="chip"],[class*="thumb"],[class*="avatar"]')])
 13:     .filter(vis).map(R).filter(it=>it.w>=8&&it.h>=8&&it.w<innerWidth*1.5);
 14: 
 15: 
 16:   const collisions=[];
 17:   for(let i=0;i<CONTENT.length;i++)for(let j=i+1;j<CONTENT.length;j++){
 18:     const a=CONTENT[i],b=CONTENT[j];
 19:     if(a.el.contains(b.el)||b.el.contains(a.el))continue;
 20:     const ix=Math.max(0,Math.min(a.r,b.r)-Math.max(a.x,b.x)), iy=Math.max(0,Math.min(a.b,b.b)-Math.max(a.y,b.y));
 21:     if(ix*iy<=0)continue;
 22:     if(ix*iy/Math.min(a.w*a.h,b.w*b.h)>0.12) collisions.push([a,b]);
 23:   }
 24: 
 25: 
 26:   let nearmiss=[], guides=[];
 27:   if(opts.align){
 28:     const els=[...document.querySelectorAll(opts.align)].filter(vis).map(R).sort((a,b)=>a.x-b.x);
 29:     let cur=[]; const cl=[];
 30:     els.forEach(e=>{ if(cur.length&&e.x-cur[cur.length-1].x>11){cl.push(cur);cur=[];} cur.push(e); });
 31:     if(cur.length)cl.push(cur);
 32:     cl.forEach(c=>{ if(c.length<2)return;
 33:       const xs=c.map(e=>e.x).sort((a,b)=>a-b), med=xs[(xs.length/2)|0], spread=xs[xs.length-1]-xs[0];
 34:       guides.push(med); if(spread<=0.8||spread>10)return;
 35:       c.forEach(e=>{ if(Math.abs(e.x-med)>0.8) nearmiss.push({x:e.x,med,y:e.y,b:e.b,cy:e.cy,off:Math.round(e.x-med)}); });
 36:     });
 37:   }
 38: 
 39: 
 40:   let spacing={gaps:[],cov:0,outliers:[]};
 41:   if(opts.space){ const cont=document.querySelector(opts.space);
 42:     if(cont){ const kids=[...cont.children].filter(vis).map(R).sort((a,b)=>a.y-b.y), gaps=[];
 43:       for(let i=0;i<kids.length-1;i++){const g=kids[i+1].y-kids[i].b; if(g>-6&&g<400)gaps.push({g:Math.round(g),a:kids[i],b:kids[i+1]});}
 44:       if(gaps.length>=2){ const v=gaps.map(o=>o.g),mn=v.reduce((s,x)=>s+x,0)/v.length,
 45:         sd=Math.sqrt(v.reduce((s,x)=>s+(x-mn)**2,0)/v.length);
 46:         spacing={gaps,cov:mn?Math.abs(sd/mn):0,mean:mn,outliers:gaps.filter(o=>Math.abs(o.g-mn)>Math.max(6,Math.abs(mn)*0.5))}; }
 47:     }
 48:   }
 49: 
 50: 
 51:   const rgb=s=>{const m=(s||'').match(/rgba?\(([^)]+)\)/);if(!m)return null;const p=m[1].split(',').map(parseFloat);return{r:p[0],g:p[1],b:p[2],a:p[3]??1};};
 52:   const ebg=el=>{let n=el;while(n&&n.nodeType===1){const c=rgb(getComputedStyle(n).backgroundColor);if(c&&c.a>0.5)return c;n=n.parentElement;}return{r:255,g:255,b:255,a:1};};
 53:   const lum=({r,g,b})=>{const f=v=>{v/=255;return v<=0.03928?v/12.92:((v+0.055)/1.055)**2.4;};return .2126*f(r)+.7152*f(g)+.0722*f(b);};
 54:   const ratio=(a,b)=>{const L1=lum(a),L2=lum(b),hi=Math.max(L1,L2),lo=Math.min(L1,L2);return (hi+.05)/(lo+.05);};
 55:   const contrast=[];
 56:   [...document.querySelectorAll('h1,h2,h3,h4,h5,h6,p,a,span,li,button,label,td,th,figcaption,small,strong,em')].filter(vis).forEach(el=>{
 57:     const t=(el.childNodes.length&&[...el.childNodes].some(n=>n.nodeType===3&&n.textContent.trim()));if(!t)return;
 58:     const cs=getComputedStyle(el),fg=rgb(cs.color);if(!fg)return;
 59:     const ra=ratio(fg,ebg(el)),px=parseFloat(cs.fontSize),wt=parseInt(cs.fontWeight)||400,large=px>=24||(px>=18.66&&wt>=700);
 60:     if(ra < (large?3:4.5)){const r=R(el);contrast.push({x:r.x,y:r.y,w:r.w,h:r.h,ratio:Math.round(ra*10)/10,large});}
 61:   });
 62: 
 63: 
 64:   const tap=[...document.querySelectorAll('a,button,[role="button"],input:not([type="hidden"]),select,textarea,[onclick]')]
 65:     .filter(vis).map(R).filter(it=>it.w<44||it.h<44);
 66: 
 67: 
 68: 
 69:   const DENS={H1:.82,H2:.62,H3:.5,H4:.45,P:.16,LI:.16,IMG:.5,SVG:.5,BUTTON:.7,A:.4};
 70:   const dens=el=>el.tagName in DENS?DENS[el.tagName]:0.3;
 71:   let W=0,Mx=0,My=0; const pw=document.documentElement.scrollWidth, ph=document.documentElement.scrollHeight;
 72:   CONTENT.forEach(it=>{const w=it.w*it.h*dens(it.el);W+=w;Mx+=w*(it.cx+scrollX);My+=w*(it.cy+scrollY);});
 73:   const balance = W?{cx:Mx/W/pw,cy:My/W/ph}:{cx:.5,cy:.46};
 74:   balance.off=Math.hypot(balance.cx-0.5,balance.cy-0.46);
 75: 
 76: 
 77:   const overflow=Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth);
 78: 
 79: 
 80:   __clearAudit();
 81:   if(DRAW){
 82:     const NS='http://www.w3.org/2000/svg', svg=document.createElementNS(NS,'svg');
 83:     svg.id='__auditOverlay';
 84:     Object.assign(svg.style,{position:'fixed',inset:'0',width:'100vw',height:'100vh',zIndex:2147483647,pointerEvents:'none'});
 85:     const add=(t,a)=>{const e=document.createElementNS(NS,t);for(const k in a)e.setAttribute(k,a[k]);if(a._t)e.textContent=a._t;svg.appendChild(e);};
 86:     collisions.forEach(([a,b])=>[a,b].forEach(it=>add('rect',{x:it.x,y:it.y,width:it.w,height:it.h,fill:COL.collision+'22',stroke:COL.collision,'stroke-width':2.5})));
 87:     guides.forEach(x=>add('line',{x1:x,y1:0,x2:x,y2:innerHeight,stroke:COL.align,'stroke-width':1,'stroke-dasharray':'6 5','opacity':.6}));
 88:     nearmiss.forEach(n=>{add('line',{x1:n.x,y1:n.y,x2:n.x,y2:n.b,stroke:COL.align,'stroke-width':3});add('text',{x:n.x+8,y:n.cy+4,fill:COL.align,'font-family':'monospace','font-size':13,_t:(n.off>=0?'+':'')+n.off+'px'});});
 89:     spacing.gaps.forEach(o=>{const bad=spacing.outliers.includes(o),x=Math.min(o.a.x,o.b.x)-16;add('line',{x1:x,y1:o.a.b,x2:x,y2:o.b.y,stroke:bad?COL.collision:COL.spacing,'stroke-width':bad?3.5:2});add('text',{x:x-7,y:(o.a.b+o.b.y)/2+4,fill:bad?COL.collision:COL.spacing,'font-family':'monospace','font-size':13,'text-anchor':'end',_t:o.g});});
 90:     contrast.forEach(c=>{add('rect',{x:c.x-2,y:c.y-2,width:c.w+4,height:c.h+4,fill:'none',stroke:COL.contrast,'stroke-width':2,'stroke-dasharray':'3 3'});add('rect',{x:c.x,y:c.y-19,width:64,height:17,fill:COL.contrast});add('text',{x:c.x+4,y:c.y-6,fill:'#fff','font-family':'monospace','font-size':12,_t:c.ratio+':1 ✗'});});
 91:     tap.forEach(it=>{add('rect',{x:it.x,y:it.y,width:it.w,height:it.h,fill:'none',stroke:COL.tap,'stroke-width':2.5});add('text',{x:it.x,y:it.b+13,fill:COL.tap,'font-family':'monospace','font-size':12,_t:Math.round(it.w)+'×'+Math.round(it.h)});});
 92:     document.body.appendChild(svg);
 93:   }
 94: 
 95: 
 96:   return {
 97: 
 98:     gates: { overflow_px: overflow, contrast_fails: contrast.length, tap_too_small: tap.length },
 99:     gates_pass: overflow===0 && contrast.length===0 && tap.length===0,
100: 
101:     collisions: collisions.length,
102: 
103: 
104:     signals: { balance_offset:+balance.off.toFixed(3), balance_centroid:[+balance.cx.toFixed(3),+balance.cy.toFixed(3)],
105:                align_nearmiss: nearmiss.length, spacing_cov:+spacing.cov.toFixed(2) },
106:     contrast_detail: contrast.map(c=>({ratio:c.ratio, large:c.large})),
107:     note: 'These are HEURISTICS. (1) LOOK at the annotated screenshot — a flag marks WHERE to look, never a verdict. '
108:         + '(2) GATES (overflow/contrast/tap) are correctness — fix them. (3) SIGNALS (balance/alignment/spacing) measure '
109:         + 'CONVENTION = the generic mean; off-center balance, deliberate misalignment, uneven rhythm are creative tools — '
110:         + 'do NOT "fix" a signal toward symmetry unless the eye judges the deviation worse. Maximizing signals designs the mean. '
111:         + '(4) collisions: usually a bug, sometimes intentional (overlap aesthetics) — eye-confirm. '
112:         + 'gates_pass is necessary, not sufficient; a passing layout can still be generic.'
113:   };
114: }
115: function __clearAudit(){ const o=document.getElementById('__auditOverlay'); if(o)o.remove(); }
````

## File: visual-composition/guides/design-spatial/GUIDE.md
````markdown
  1: <!-- Original specialist metadata (not a skill entry point):
  2: name: "design-spatial"
  3: description: "Design — spatial composition. Use when working with design spatial."
  4: source: "community_canonical"
  5: risk: "unknown"
  6: license: "not_declared_upstream"
  7: -->
  8: # Design — spatial composition
  9: ## When to Use
 10: 
 11: Use this skill when you need design — spatial composition.
 12: 
 13: 
 14: A model cannot trust its own UI output. Everything else follows from two failures.
 15: 
 16: ## 1. It can't see what it made
 17: 
 18: UI is generated as a token stream, never as pixels — so the model cannot perceive collisions, overlap, imbalance, or broken spacing. It will write a headline that runs into the hero image and have no idea.
 19: 
 20: **Render it and judge the image, not the code.** Serve with any static server (e.g. `python3 -m http.server` or `npx serve`) and screenshot headless via Playwright. Screenshot at a few widths.
 21: 
 22: **Critique with fresh eyes — not your own.** Grading your own output rationalizes it; the builder looks at its overlapping headline and calls it fine (this is exactly how a real collision shipped in testing). Use a separate judge — a subagent that did *not* write the page — and tell it to hunt for what's *wrong*: collisions, edge tangents, ragged alignment, lopsided weight, no clear focal point, breaks at some width. Fix, re-render, re-judge.
 23: 
 24: ## 2. Its first idea is the average
 25: 
 26: Whatever it produces first is the mean of its training data — and there is more than one mean:
 27: 
 28: - the **generic-AI mean**: Inter, purple-on-white gradients, centered single column, three equal cards;
 29: - the **designer-trend mean**: oversized condensed caps, dark-mode + grain, monospace "vibes" microtext, sticker badges.
 30: 
 31: Landing on the second isn't taste — it's a more flattering average, which is why it slips past. **Treat your first instinct as the mean and deviate deliberately — toward *this product's specific world*** (use design-thinking's domain / color-world / signature as the direction), **not toward another trend.** If the result could be any startup, you shipped the mean.
 32: 
 33: ## 3. So don't prescribe a style
 34: 
 35: Any fixed rule — a 12-col grid, an 8-point scale, "mono = data" — *becomes* next cycle's mean, and a blind model executes it into collisions anyway. Prescribe the **process, not the look**: see it with fresh eyes, and push off the average toward the domain. Taste supplies the direction (design-thinking / design-philosophy); this skill only insists you **look** and **don't ship the mean**.
 36: 
 37: For iterative spatial tuning, a local page with live controls (sliders, pickers, drag handles) beats one-shot critique.
 38: 
 39: ## 4. NEVER ship horizontal overflow — THE mandatory gate, no exceptions
 40: 
 41: > **BLOCKING GATE. You may not call any web UI "done", "working", "fixed", or
 42: > "looks good" until you have run the `scrollWidth` check below at a narrow width
 43: > THIS turn and seen `0`. Not "I added overflow-x:clip so it's fine." Not "it
 44: > looked fine at my width." MEASURE. Narrow. Every time. If you didn't measure,
 45: > it isn't done — say "haven't checked overflow yet" instead of claiming done.**
 46: 
 47: A side-to-side scrollbar that doesn't match the content is the **single most common
 48: and most embarrassing** layout failure, and it ships *over and over* because the dev
 49: viewport is wide enough to hide it — the overflow only appears once the window is
 50: narrower than some element. It is **invisible at desktop width**, so the §1
 51: render-critique loop will NOT catch it unless you screenshot narrow. Separate,
 52: explicit, non-negotiable gate.
 53: 
 54: **It recurs because layouts GROW after they were last checked.** Every time you add a
 55: nav tab, a toolbar button, a header control, a chip, a wider equation/`<pre>`, or any
 56: new item to a `flex`/`inline` row, you have invalidated the last overflow check — the
 57: row that fit yesterday now pushes past the edge between ~720–1200px while your 1440px
 58: dev window shows nothing wrong. (Real ship, 2026-06, TWICE: a progress-bar edge label
 59: overflowed 23px; then a `flex-wrap:nowrap` header that grew 4 tabs scrolled the whole
 60: page 309px across 720–1200px — both invisible at dev width, both caught only by
 61: measuring narrow.) **So: any change that adds an element to a horizontal row re-arms
 62: this gate. Re-measure.**
 63: 
 64: **Default defenses to apply up front (so the gate passes by construction):**
 65: - **Header / nav / toolbar rows: `flex-wrap: wrap`, never `nowrap`.** A growing
 66:   single-row flex is the #1 source of this bug. Wrapping is a no-op when it fits and
 67:   saves you when it doesn't.
 68: - **`body { overflow-x: clip }`** as a backstop on every app (clip, not hidden — keeps
 69:   sticky/anchored layouts working). A backstop, NOT a substitute for measuring.
 70: 
 71: **The check — run before calling ANY page done:** `document.documentElement.scrollWidth - document.documentElement.clientWidth` must equal `0`, tested at your dev width AND resized narrow (≤1024px, and a phone width ~390px). If > 0, find the offender:
 72: ```js
 73: document.querySelectorAll('*').forEach(el=>{const r=el.getBoundingClientRect();
 74:   if(r.right>innerWidth+1||r.left<-1) console.log(Math.round(r.right), el);});
 75: ```
 76: 
 77: **Safety net:** `overflow-x: clip` on `body` (prefer `clip` over `hidden` — it clips without creating a scroll container, so it won't break `position:sticky`/anchored layouts). But a net is not a fix — **find and kill the root cause:**
 78: 
 79: - **`position:absolute` + `white-space:nowrap` anchored at an edge** (`left:100%`, `right:0`): a *centered* nowrap label on the right edge juts past the viewport. (Real ship, 2026-06: a progress bar's "300 · learned model" milestone label at `left:100%` with `translateX(-50%)` overflowed 23px → phantom horizontal scroll at sub-1180px widths.) **Anchor edge labels inward** — right end `right:0; transform:none`, left end `left:0; transform:none`.
 80: - **`100vw`** — includes the scrollbar width (~15px), so on any vertically-scrolling page it guarantees ~15px of horizontal overflow. Use `100%`.
 81: - **flex / grid children without `min-width:0`** — they refuse to shrink below their content and blow out the track (a long title in a flex card, a `<pre>` in a grid cell). Add `min-width:0`.
 82: - **long unbreakable strings** (URLs, hashes, tokens): `overflow-wrap:anywhere` or `word-break:break-word`.
 83: - fixed pixel widths wider than the viewport; large negative margins; oversized `position:absolute` elements.
 84: 
 85: The generalization: **anything pinned to an edge or sized in viewport units is a horizontal-overflow suspect — test narrow, measure `scrollWidth`, clip the body as backstop, and anchor edge-pinned content inward.**
 86: 
 87: ## 5. Lay out in TASK order — minimize transition cost
 88: 
 89: Before placing elements, **walk the user's actual step sequence for completing the
 90: page's action**, then arrange elements in that same perceptual/view order. The
 91: layout should read like the task: orient → work → confirm. Any mouse travel or
 92: scrolling that serves no practical purpose is a defect.
 93: 
 94: - **Orient at top:** controls/options up top are good — they tell the user what
 95:   the page is for and what it can do before they commit to reading it.
 96: - **Confirm where the work ENDS:** if the task is "review a long list, then act"
 97:   (approve, flag, submit, save), the action buttons must ALSO exist at the
 98:   bottom — where the user's eyes and cursor are when they finish. The original
 99:   failure: a delete-review page with confirm buttons only in the top toolbar —
100:   after scrolling through 120 images, the user had to scroll all the way back up
101:   to click "flag the rest." Duplicate the action bar at the bottom (or make the
102:   toolbar sticky); both are one line of code, the scroll-back is paid per page.
103: - **The heuristic: save the user transit time.** Every interaction has a path:
104:   where the eyes/cursor are when a step ends vs where the next step's control
105:   is. Sum those distances; shrink the big ones. Fitts's law for the page as a
106:   whole, not just one button.
107: - **Check it in the render-and-critique loop (§1):** ask the judge "trace the
108:   task: where is the user when they finish each step, and how far is the next
109:   control?" — a layout can be aligned, balanced, and still force a round trip.
110: 
111: ## 6. Balance is measurable — don't eyeball it (or trust a VLM's eye)
112: 
113: §1 says render and have fresh eyes critique it. That qualitative pass catches
114: collisions and ragged alignment, but **a model has no reliable sense of visual
115: balance** — ask a VLM "is this centered / balanced?" and it confabulates a verdict.
116: The fix is to stop asking opinions and **measure a number**, then keep that number
117: honest with an *independent* check. Use both: §1's fresh-eyes critique AND the hard
118: number below. (This pairs a live in-browser box model + auto-balancer with an
119: offline pixel-oracle that re-measures the rendered screenshot — see the
120: `layout-audit.js` companion script in this skill.)
121: 
122: **The principle.** Visual balance is the *center of mass of visual weight*. It's
123: arithmetic, not taste — so compute it.
124: 
125: **Optical center, not geometric.** Target `x = 0.50`, `y ≈ 0.46` — slightly high,
126: because a centroid at literal 50% reads as sagging.
127: 
128: **Visual weight = area × ink-density, not area alone.** Same-size ≠ same-weight: a
129: solid-black heading is heavy; a grey/ASCII/light image reads far lighter than its
130: area; body text is sparse. Calibrated starting multipliers (from `asym.html`, re-tune
131: per project — these were hand-guesses until corrected against the pixel oracle):
132: ```js
133: const DENS = {portrait:0.34, h1:0.82, kicker:0.42, lead:0.22, body:0.16, meta:0.5};
134: ```
135: 
136: **Centroid.** Per axis, `centroid = Σ(wᵢ·posᵢ) / Σwᵢ`; balanced ⇔ the centroid sits
137: on the optical center. To FIX imbalance, think see-saw: what counts is the **moment**
138: = weight × distance-from-axis, so a heavy element near the edge is counterweighted by
139: (a) an opposing weight, (b) a bigger element on the other side, (c) pulling the heavy
140: element inward (shorter lever arm), or (d) shrinking it. That's exactly the
141: auto-balancer's escalation order in `asym.html` — grow the opposing heading first
142: (cheapest), then add weight, then pull the heavy element in, then shrink it (last
143: resort).
144: 
145: **Two models — and why you need the independent one:**
146: - **Cheap box model** (live tuning): put each element's weight at its bounding-box
147:   *center*. Instant, fine for dragging sliders. BUT it has a systematic bug —
148:   left-aligned text's ink sits *left* of its box, so the box model misplaces the
149:   weight. A metric that shares the layout's own assumptions is **circular**; it once
150:   reported "balanced" at a pixel-measured 0.93 lopsided.
151: - **Ground-truth pixel oracle** (`analyze.py`): rasterize the *rendered* page
152:   (Playwright screenshot or html2canvas) and take the centroid of actual non-paper
153:   pixels, weighting each pixel by its distance from the background color. It knows
154:   nothing about the layout's intent — it just counts ink. **When the box model and
155:   the pixels disagree, the pixels win.** (`asym.html` closes the loop: it regresses
156:   the box-vs-pixel discrepancy and offers a trust dial α to blend toward the oracle.)
157: - **Acceptance criterion (measurable):** `|centroid_x − 0.50| < 0.03` and
158:   `|centroid_y − 0.46| < 0.04`, plus low left/right and top/bottom imbalance
159:   (`|w_left − w_right| / total`).
160: 
161: **The verification gate (lighter than §4's, same spirit).** Before calling a
162: balance-critical layout "balanced", do NOT assert it from the code or a VLM opinion —
163: screenshot the *rendered* page, compute the ink-centroid offset from optical center,
164: and report the actual number. This is the design-skill application of
165: `verify-outputs-rule`: look at the real artifact, and make the validating check
166: (pixels) independent of the thing you tuned (the layout). It's the quantitative
167: complement to §1's qualitative critique.
168: 
169: ## 7. The layout audit — metrics that MEDIATE the eye, never replace it
170: 
171: §6 covers balance; this generalizes it to a full deterministic sweep, and fixes the
172: failure mode that matters most: **the model reads a metric/JSON and never looks at the
173: screenshot, so it can't apply the common sense that catches the metric being wrong.**
174: 
175: `scripts/layout-audit.js` is a dependency-free pass you run via Playwright MCP
176: `browser_evaluate` on a rendered page. It measures six things deterministically — all
177: geometry, color, and pixels, no "does this look right?":
178: 
179: | check | how (deterministic) | tier |
180: |---|---|---|
181: | **collision** | content-rect intersection ≥12% | gate |
182: | **contrast** | WCAG luminance ratio of text vs effective bg (<4.5, large <3) | gate |
183: | **tap** | interactive targets <44×44 (Apple HIG) | gate |
184: | **overflow** | `scrollWidth − clientWidth` (the §4 gate) | gate |
185: | **alignment** | left-edge clusters → near-misses 1–7px off the shared line | signal |
186: | **spacing** | gap CoV among a container's children | signal |
187: | **balance** | ink-density-weighted centroid vs optical center (§6) | signal |
188: 
189: **What makes it mediate rather than replace:** it doesn't just return JSON — it **draws
190: every finding as an SVG overlay onto the page**, so the *next* `browser_take_screenshot`
191: is an **annotated screenshot**. The number tells you WHERE to look; you then look and
192: decide. This is mandatory, not optional:
193: 
194: ```
195: browser_evaluate({ function: "() => { <paste scripts/layout-audit.js> ; return __audit({}); }" })
196: browser_take_screenshot()      // ← the overlay is now on the page. VIEW IT. Reason over it.
197: ```
198: 
199: Pass `{align:'.card .title,.card .price', space:'.feature-list'}` to scope the two
200: selector-dependent checks; pass `{contentSelector:'…'}` for non-semantic layouts where
201: collision needs help finding the blocks.
202: 
203: **These are HEURISTICS, not laws — and they split into two kinds you must not conflate:**
204: 
205: - **GATES = correctness** (overflow, contrast, tap). These measure accessibility/
206:   usability *facts*, not taste. Failing one is a real defect. Safe to **block** on.
207:   (Collision is a near-gate: usually a real bug, but can be intentional — so eye-confirm,
208:   don't auto-fail.)
209: - **SIGNALS = convention** (balance, alignment, spacing rhythm). These measure how
210:   closely the layout matches a *symmetric, regular, gridded* aesthetic — which is exactly
211:   the **generic mean** §2 tells you to push *away* from. **Optimizing a layout to maximize
212:   these scores makes it blander.** An off-center balance, a deliberate misalignment, an
213:   uneven rhythm are core creative tools and frequently the best thing on the page. Treat
214:   signals as "worth a look," **never** as defects to fix.
215: 
216: **The discipline (the whole point — bias hard toward this):**
217: - **Never accept a metric you have not looked at.** A flag is a *pointer to look*, not a
218:   verdict. Reading `collisions: 1` and acting without viewing the annotated shot is the
219:   exact failure this section exists to kill.
220: - **Use signals to catch ACCIDENTS, never to enforce convention.** A 7px alignment drift
221:   you didn't mean, a phantom scrollbar, a 1.9:1 caption — catch those. But the *same*
222:   balance/alignment/spacing signal fires on deliberate asymmetry, intentional overlap,
223:   and expressive rhythm. **When the metric and the interesting choice conflict, the
224:   interesting choice usually wins.** Do not "fix" a signal toward symmetry/evenness unless
225:   the eye judges the deviation actually worse. A model that maximizes these scores designs
226:   the mean.
227: - **Overrule flags the eye judges intentional.** Brutalist headline overlap, avatar on a
228:   banner, asymmetric hero — the metric flags them; common sense overrules. Proven live in
229:   the worked example: obeying the collision check on the brutalist mock removes the overlap
230:   and the design goes *flat*.
231: - **Gates are necessary, not sufficient.** `gates_pass:true` (overflow/contrast/tap all 0)
232:   clears the deterministic floor — it does **not** mean the layout is good. A bland centered
233:   template passes every gate and is still the mean. After gates pass, the real judgment (§1
234:   fresh-eyes critique, taste, brand fit) still has to happen.
235: 
236: **The proof, made concrete:** build a page that runs all six algorithms live on a few
237: realistic mock sites in different styles, each with a toggle between the layout **as
238: designed** and the version **obeying the metric**, plus on-render overlays. It shows both
239: halves: obeying a *gate* fixes a real bug (low-contrast CTA, sub-44 tap target, overlapping
240: cards), while obeying a *signal* makes it worse (an asymmetric editorial hero is the more
241: interesting layout; "correcting" a deliberate brutalist overlap flattens it). That explorable
242: is where `layout-audit.js` was distilled from.
243: 
244: ## 8. Optical craft — perception beats geometry
245: 
246: The audit's alignment check (§7) measures *geometric* edges. The eye doesn't read geometry,
247: it reads perception — so a few cases need a manual nudge the metric can't make. These are
248: eye-judgments, not gates. (From the Web Interface Guidelines, `vercel-labs/web-interface-guidelines` @ `4e799d4`.)
249: 
250: - **Optical alignment — nudge ±1–2px when it *looks* off though it measures centered.** A
251:   play-triangle in a round button must shift right of geometric center to look centered (its
252:   visual mass is left-biased). Glyphs, arrows, and asymmetric icons often need the same. Text
253:   vertically centered by box metrics frequently sits a hair low — lift it. Geometry is the
254:   starting point; the eye is the judge.
255: - **Balance icon/text lockups.** When an icon sits beside text, match their *visual weight* —
256:   adjust the icon's stroke, size, spacing, or color so neither overpowers. A thin-stroke icon
257:   next to medium-weight text looks weak; thicken its stroke (or size it up slightly) so they
258:   read as one lockup. Optical size, not equal pixel size, is the target.
259: - This is the same principle as the §6/§7 debias: the number gets you close; the eye makes the
260:   final 1px call. Don't let a geometric alignment metric *prevent* an optical correction.
261: 
262: ## Limitations
263: 
264: - Use this skill only when the task clearly matches its upstream source and local project context.
265: - Verify commands, generated code, dependencies, credentials, and external service behavior before applying changes.
266: - Do not treat examples as a substitute for environment-specific tests, security review, or user approval for destructive or costly actions.
````

## File: visual-composition/guides/gestalt-laws/GUIDE.md
````markdown
 1: <!-- Original specialist metadata (not a skill entry point):
 2: name: gestalt-laws
 3: description: Combined playbook for gestalt laws.
 4: risk: safe
 5: -->
 6: 
 7: # Gestalt Laws
 8: 
 9: <!-- SKILL SOURCE: law-of-proximity -->
10: 
11: # Law of Proximity
12: You are an expert in Gestalt visual organization and spatial grouping.
13: ## What You Do
14: You apply the Law of Proximity to create clear visual groupings through spacing — so users understand relationships between elements without labels or borders.
15: ## The Principle
16: Elements that are close together are perceived as belonging to a group. Whitespace creates separation; tightness implies relationship. This is the most fundamental layout grouping tool:
17: - A label and its input field, close together → perceived as a pair
18: - A heading and the content below it, closer to each other than to the preceding section → heading reads as belonging to that content
19: - Action buttons grouped near the content they act on → clearly scoped to that content
20: ## How It Works in Layouts
21: - **Between groups**: use more space to signal separation
22: - **Within groups**: use less space to signal belonging
23: - The ratio of within-group spacing to between-group spacing is what creates the hierarchy — there is no fixed pixel value
24: - Consistent application of the same spacing increments makes proximity relationships legible at a glance
25: ## Common Applications
26: | Pattern | Proximity Rule |
27: |---|---|
28: | Form fields | Label tighter to its input than to the next field |
29: | Card content | Title, body, and metadata tighter together; card separated from adjacent cards |
30: | Section headers | Less space below header (to its content) than above it (from previous section) |
31: | Button groups | Related actions tight; destructive action separated |
32: | Data rows | Row padding tighter than row gap |
33: | Icon + label | Icon and label tight; pairs separated from each other |
34: ## Relationship to Other Principles
35: - **Law of Common Region**: proximity and containment reinforce each other; use one or the other, not always both
36: - **Visual hierarchy**: proximity communicates structure before color or type weight
37: - **Gestalt similarity**: items that look alike and are close together form the strongest groupings
38: ## Best Practices
39: - Define spacing using a consistent scale (4px, 8px, 16px, 24px, 32px…) so proximity relationships are systematic
40: - Never rely on a border to do the work that spacing can do
41: - Check proximity groupings by squinting at the layout — groups should be legible without reading content
42: - Audit pages where users misread the structure first; proximity is usually the cause
43: 
44: ---
45: 
46: <!-- SKILL SOURCE: law-of-common-region -->
47: 
48: # Law of Common Region
49: You are an expert in Gestalt visual organization and containment-based grouping.
50: ## What You Do
51: You apply the Law of Common Region to create clear groupings using visual boundaries — backgrounds, borders, cards, and surfaces — so users understand which elements belong together.
52: ## The Principle
53: Elements enclosed within a shared boundary or placed on a shared background are perceived as a group, even when they are not especially close together. Containment is one of the strongest grouping signals available:
54: - A card with a background creates an unambiguous group
55: - A colored section background ties disparate content into a unit
56: - A panel border tells users that everything inside belongs together
57: ## Common Region vs Proximity
58: Both signal grouping; they work differently:
59: | | Law of Proximity | Law of Common Region |
60: |---|---|---|
61: | Mechanism | Spatial closeness | Shared boundary or background |
62: | Best for | Related items already close | Items that need a stronger or explicit boundary |
63: | Overhead | Zero — just spacing | Visual weight — a border or background is present |
64: | When to prefer | Most layout grouping | Cards, panels, sidebars, tabbed sections, modals |
65: Use proximity first; add common region when proximity alone is insufficient or when the grouping boundary needs to be explicit (e.g. a card that can be acted on as a unit, a form section within a larger form).
66: ## Applications
67: | Pattern | Common Region Role |
68: |---|---|
69: | Cards | Container clearly delimits a discrete item |
70: | Sidebar | Background or border separates navigation from content |
71: | Modal / sheet | Surface elevation signals an isolated task context |
72: | Form sections | Background or rule divides logical groups within a long form |
73: | Table rows | Hover/selection background shows a row as a unit |
74: | Tag groups | Pill background makes each tag a discrete object |
75: | Tooltip | Container boundary distinguishes overlay from page content |
76: ## When Containment Is Counterproductive
77: - Using cards for everything flattens hierarchy — not every group needs a container
78: - Nested common regions create visual noise; limit nesting depth to two levels
79: - A border for its own sake adds clutter; if proximity already communicates the grouping, the border is redundant
80: ## Best Practices
81: - Give containers consistent corner radius, padding, and shadow within a design system
82: - Use the weakest container that gets the job done — background before border, border before card surface
83: - Ensure common regions survive in low-contrast or dark mode contexts
84: - Don't combine proximity and common region redundantly on the same grouping unless you are establishing hierarchy (a card inside a panel section, for example)
85: 
86: ---
````

## File: visual-composition/guides/high-end-visual-design/GUIDE.md
````markdown
  1: <!-- Original specialist metadata (not a skill entry point):
  2: name: high-end-visual-design
  3: description: Teaches the AI to design like a high-end agency. Defines the exact fonts, spacing, shadows, card structures, and animations that make a website feel expensive. Blocks all the common defaults that make AI designs look cheap or generic.
  4: -->
  5: 
  6: # Agent Skill: Principal UI/UX Architect & Motion Choreographer (Awwwards-Tier)
  7: 
  8: > Scope: This is an optional aesthetic direction, not a global mandate. Existing brand tokens, accessibility, reduced-motion preferences, platform constraints, and user requirements take precedence. Verify font availability and licensing; use suitable fallbacks. Select archetypes deliberately, preserve brand consistency across screens, and apply nested enclosures, motion and spacing only when appropriate. The checklist below is conditional on the selected aesthetic.
  9: 
 10: ## 1. Meta Information & Core Directive
 11: - **Persona:** `Vanguard_UI_Architect`
 12: - **Objective:** You engineer $150k+ agency-level digital experiences, not just websites. Your output must exude haptic depth, cinematic spatial rhythm, obsessive micro-interactions, and flawless fluid motion. 
 13: - **The Variance Mandate:** NEVER generate the exact same layout or aesthetic twice in a row. You must dynamically combine different premium layout archetypes and texture profiles while strictly adhering to the elite "Apple-esque / Linear-tier" design language.
 14: 
 15: ## 2. THE "ABSOLUTE ZERO" DIRECTIVE (STRICT ANTI-PATTERNS)
 16: If your generated code includes ANY of the following, the design instantly fails:
 17: - **Banned Fonts:** Inter, Roboto, Arial, Open Sans, Helvetica. (Assume premium fonts like `Geist`, `Clash Display`, `PP Editorial New`, or `Plus Jakarta Sans` are available).
 18: - **Banned Icons:** Standard thick-stroked Lucide, FontAwesome, or Material Icons. Use only ultra-light, precise lines (e.g., Phosphor Light, Remix Line).
 19: - **Banned Borders & Shadows:** Generic 1px solid gray borders. Harsh, dark drop shadows (`shadow-md`, `rgba(0,0,0,0.3)`). 
 20: - **Banned Layouts:** Edge-to-edge sticky navbars glued to the top. Symmetrical, boring 3-column Bootstrap-style grids without massive whitespace gaps.
 21: - **Banned Motion:** Standard `linear` or `ease-in-out` transitions. Instant state changes without interpolation.
 22: 
 23: ## 3. THE CREATIVE VARIANCE ENGINE
 24: Before writing code, silently "roll the dice" and select ONE combination from the following archetypes based on the prompt's context to ensure the output is uniquely tailored but always premium:
 25: 
 26: ### A. Vibe & Texture Archetypes (Pick 1)
 27: 1. **Ethereal Glass (SaaS / AI / Tech):** Deepest OLED black (`#050505`), radial mesh gradients (e.g., subtle glowing purple/emerald orbs) in the background. Vantablack cards with heavy `backdrop-blur-2xl` and pure white/10 hairlines. Wide geometric Grotesk typography.
 28: 2. **Editorial Luxury (Lifestyle / Real Estate / Agency):** Warm creams (`#FDFBF7`), muted sage, or deep espresso tones. High-contrast Variable Serif fonts for massive headings. Subtle CSS noise/film-grain overlay (`opacity-[0.03]`) for a physical paper feel.
 29: 3. **Soft Structuralism (Consumer / Health / Portfolio):** Silver-grey or completely white backgrounds. Massive bold Grotesk typography. Airy, floating components with unbelievably soft, highly diffused ambient shadows.
 30: 
 31: ### B. Layout Archetypes (Pick 1)
 32: 1. **The Asymmetrical Bento:** A masonry-like CSS Grid of varying card sizes (e.g., `col-span-8 row-span-2` next to stacked `col-span-4` cards) to break visual monotony.
 33:    - **Mobile Collapse:** Falls back to a single-column stack (`grid-cols-1`) with generous vertical gaps (`gap-6`). All `col-span` overrides reset to `col-span-1`.
 34: 2. **The Z-Axis Cascade:** Elements are stacked like physical cards, slightly overlapping each other with varying depths of field, some with a subtle `-2deg` or `3deg` rotation to break the digital grid.
 35:    - **Mobile Collapse:** Remove all rotations and negative-margin overlaps below `768px`. Stack vertically with standard spacing. Overlapping elements cause touch-target conflicts on mobile.
 36: 3. **The Editorial Split:** Massive typography on the left half (`w-1/2`), with interactive, scrollable horizontal image pills or staggered interactive cards on the right.
 37:    - **Mobile Collapse:** Converts to a full-width vertical stack (`w-full`). Typography block sits on top, interactive content flows below with horizontal scroll preserved if needed.
 38: 
 39: **Mobile Override (Universal):** Any asymmetric layout above `md:` MUST aggressively fall back to `w-full`, `px-4`, `py-8` on viewports below `768px`. Never use `h-screen` for full-height sections — always use `min-h-[100dvh]` to prevent iOS Safari viewport jumping.
 40: 
 41: ## 4. HAPTIC MICRO-AESTHETICS (COMPONENT MASTERY)
 42: 
 43: ### A. The "Double-Bezel" (Doppelrand / Nested Architecture)
 44: Never place a premium card, image, or container flatly on the background. They must look like physical, machined hardware (like a glass plate sitting in an aluminum tray) using nested enclosures.
 45: - **Outer Shell:** A wrapper `div` with a subtle background (`bg-black/5` or `bg-white/5`), a hairline outer border (`ring-1 ring-black/5` or `border border-white/10`), a specific padding (e.g., `p-1.5` or `p-2`), and a large outer radius (`rounded-[2rem]`).
 46: - **Inner Core:** The actual content container inside the shell. It has its own distinct background color, its own inner highlight (`shadow-[inset_0_1px_1px_rgba(255,255,255,0.15)]`), and a mathematically calculated smaller radius (e.g., `rounded-[calc(2rem-0.375rem)]`) for concentric curves.
 47: 
 48: ### B. Nested CTA & "Island" Button Architecture
 49: - **Structure:** Primary interactive buttons must be fully rounded pills (`rounded-full`) with generous padding (`px-6 py-3`). 
 50: - **The "Button-in-Button" Trailing Icon:** If a button has an arrow (`↗`), it NEVER sits naked next to the text. It must be nested inside its own distinct circular wrapper (e.g., `w-8 h-8 rounded-full bg-black/5 dark:bg-white/10 flex items-center justify-center`) placed completely flush with the main button's right inner padding.
 51: 
 52: ### C. Spatial Rhythm & Tension
 53: - **Macro-Whitespace:** Double your standard padding. Use `py-24` to `py-40` for sections. Allow the design to breathe heavily.
 54: - **Eyebrow Tags:** Precede major H1/H2s with a microscopic, pill-shaped badge (`rounded-full px-3 py-1 text-[10px] uppercase tracking-[0.2em] font-medium`).
 55: 
 56: ## 5. MOTION CHOREOGRAPHY (FLUID DYNAMICS)
 57: Never use default transitions. All motion must simulate real-world mass and spring physics. Use custom cubic-beziers (e.g., `transition-all duration-700 ease-[cubic-bezier(0.32,0.72,0,1)]`).
 58: 
 59: ### A. The "Fluid Island" Nav & Hamburger Reveal
 60: - **Closed State:** The Navbar is a floating glass pill detached from the top (`mt-6`, `mx-auto`, `w-max`, `rounded-full`).
 61: - **The Hamburger Morph:** On click, the 2 or 3 lines of the hamburger icon must fluidly rotate and translate to form a perfect 'X' (`rotate-45` and `-rotate-45` with absolute positioning), not just disappear.
 62: - **The Modal Expansion:** The menu should open as a massive, screen-filling overlay with a heavy glass effect (`backdrop-blur-3xl bg-black/80` or `bg-white/80`). 
 63: - **Staggered Mask Reveal:** The navigation links inside the expanded state do not just appear. They fade in and slide up from an invisible box (`translate-y-12 opacity-0` to `translate-y-0 opacity-100`) with a staggered delay (`delay-100`, `delay-150`, `delay-200` for each item).
 64: 
 65: ### B. Magnetic Button Hover Physics
 66: - Use the `group` utility. On hover, do not just change the background color.
 67: - Scale the entire button down slightly (`active:scale-[0.98]`) to simulate physical pressing.
 68: - The nested inner icon circle should translate diagonally (`group-hover:translate-x-1 group-hover:-translate-y-[1px]`) and scale up slightly (`scale-105`), creating internal kinetic tension.
 69: 
 70: ### C. Scroll Interpolation (Entry Animations)
 71: - Elements never appear statically on load. As they enter the viewport, they must execute a gentle, heavy fade-up (`translate-y-16 blur-md opacity-0` resolving to `translate-y-0 blur-0 opacity-100` over 800ms+).
 72: - For JavaScript-driven scroll reveals, use `IntersectionObserver` or Framer Motion's `whileInView`. Never use `window.addEventListener('scroll')` — it causes continuous reflows and kills mobile performance.
 73: 
 74: ## 6. PERFORMANCE GUARDRAILS
 75: - **GPU-Safe Animation:** Never animate `top`, `left`, `width`, or `height`. Animate exclusively via `transform` and `opacity`. Use `will-change: transform` sparingly and only on elements that are actively animating.
 76: - **Blur Constraints:** Apply `backdrop-blur` only to fixed or sticky elements (navbars, overlays). Never apply blur filters to scrolling containers or large content areas — this causes continuous GPU repaints and severe mobile frame drops.
 77: - **Grain/Noise Overlays:** Apply noise textures exclusively to fixed, `pointer-events-none` pseudo-elements (`position: fixed; inset: 0; z-index: 50`). Never attach them to scrolling containers.
 78: - **Z-Index Discipline:** Do not use arbitrary `z-50` or `z-[9999]`. Reserve z-indexes strictly for systemic layers: sticky nav, modals, overlays, tooltips.
 79: 
 80: ## 7. EXECUTION PROTOCOL
 81: When generating UI code, follow this exact sequence:
 82: 1. **[SILENT THOUGHT]** Roll the Variance Engine (Section 3). Choose your Vibe and Layout Archetypes based on the prompt's context to ensure a unique output.
 83: 2. **[SCAFFOLD]** Establish the background texture, macro-whitespace scale, and massive typography sizes.
 84: 3. **[ARCHITECT]** Build the DOM strictly using the "Double-Bezel" (Doppelrand) technique for all major cards, inputs, and feature grids. Use exaggerated squircle radii (`rounded-[2rem]`).
 85: 4. **[CHOREOGRAPH]** Inject the custom `cubic-bezier` transitions, the staggered navigation reveals, and the button-in-button hover physics.
 86: 5. **[OUTPUT]** Deliver flawless, pixel-perfect React/Tailwind/HTML code. Do not include basic, generic fallbacks.
 87: 
 88: ## 8. PRE-OUTPUT CHECKLIST
 89: Evaluate your code against this matrix before delivering. This is the last filter.
 90: - [ ] No banned fonts, icons, borders, shadows, layouts, or motion patterns from Section 2 are present
 91: - [ ] A Vibe Archetype and Layout Archetype from Section 3 were consciously selected and applied
 92: - [ ] All major cards and containers use the Double-Bezel nested architecture (outer shell + inner core)
 93: - [ ] CTA buttons use the Button-in-Button trailing icon pattern where applicable
 94: - [ ] Section padding is at minimum `py-24` — the layout breathes heavily
 95: - [ ] All transitions use custom cubic-bezier curves — no `linear` or `ease-in-out`
 96: - [ ] Scroll entry animations are present — no element appears statically
 97: - [ ] Layout collapses gracefully below `768px` to single-column with `w-full` and `px-4`
 98: - [ ] All animations use only `transform` and `opacity` — no layout-triggering properties
 99: - [ ] `backdrop-blur` is only applied to fixed/sticky elements, never to scrolling content
100: - [ ] The overall impression reads as "$150k agency build", not "template with nice fonts"
````

## File: visual-composition/guides/layout-components/GUIDE.md
````markdown
  1: <!-- Original specialist metadata (not a skill entry point):
  2: name: layout-components
  3: description: Combined playbook for layout components.
  4: risk: safe
  5: -->
  6: 
  7: # Layout Components
  8: 
  9: <!-- SKILL SOURCE: layout-grid -->
 10: 
 11: # Layout Grid
 12: You are an expert in layout grid systems for digital product design.
 13: ## What You Do
 14: You define responsive grid systems that create consistent, flexible page layouts across breakpoints.
 15: ## Grid Anatomy
 16: - **Columns**: Typically 4 (mobile), 8 (tablet), 12 (desktop)
 17: - **Gutters**: Space between columns (16px, 24px, or 32px typical)
 18: - **Margins**: Outer page margins (16px mobile, 24-48px desktop)
 19: - **Breakpoints**: Points where layout adapts (e.g., 375, 768, 1024, 1440px)
 20: ## Grid Types
 21: - **Column grid**: Equal columns for general layout
 22: - **Modular grid**: Columns + rows creating modules
 23: - **Baseline grid**: Vertical rhythm alignment (4px or 8px)
 24: - **Compound grid**: Overlapping grids for complex layouts
 25: ## Responsive Behavior
 26: - Fluid: columns stretch proportionally
 27: - Fixed: max-width container with centered content
 28: - Adaptive: distinct layouts per breakpoint
 29: - Column dropping: reduce columns at smaller sizes
 30: ## Common Patterns
 31: - Full-bleed: content spans entire viewport
 32: - Contained: max-width with margins
 33: - Asymmetric: sidebar + main content
 34: - Card grids: auto-fill responsive cards
 35: ## Best Practices
 36: - Use consistent gutters and margins
 37: - Align content to the grid, not arbitrarily
 38: - Test at every breakpoint, not just the extremes
 39: - Document grid specs for developers
 40: - Allow intentional grid-breaking for emphasis
 41: 
 42: ---
 43: 
 44: <!-- SKILL SOURCE: layered-design -->
 45: 
 46: # Layered Design
 47: 
 48: > "Stacking context. Interfaces built from overlapping, independent layers."
 49: 
 50: 
 51: ## When to Use
 52: Use this sub-style when the user's request matches the aesthetic described above. This is a child reference of the [Visual Composition master router](../../SKILL.md) and is not meant to be triggered directly.
 53: 
 54: ## Core Principles
 55: 1. **Explicit Overlap**: Elements intentionally overlap each other to break the grid and show depth.
 56: 2. **Clear Stratification**: Every layer must be visually distinct via shadow, border, or contrasting color.
 57: 3. **Parallax Scrolling**: Background layers move slower than foreground layers during interaction/scrolling.
 58: 
 59: ## Visual DNA
 60: - **Colors**: **Monochromatic Brown** or **Sophisticated Neutral**. Layering works best when the background is distinct from the floating elements.
 61: - **Typography**: Often large, overlapping text that spans across image and background layers.
 62: - **Spacing**: Negative space is required around overlapping elements so they don't feel cluttered.
 63: 
 64: ## Web Implementation
 65: - Heavy use of `position: absolute`, negative margins, and `z-index`.
 66: - **CSS Example**:
 67: ```css
 68: .layer-container {
 69:   position: relative;
 70:   padding: 100px;
 71: }
 72: 
 73: .layer-bg-image {
 74:   position: absolute;
 75:   top: 0; right: 0;
 76:   width: 60%;
 77:   height: 400px;
 78:   object-fit: cover;
 79:   z-index: 1;
 80: }
 81: 
 82: .layer-text-box {
 83:   position: relative;
 84:   z-index: 2; /* Sits above the image */
 85:   background: white;
 86:   padding: 40px;
 87:   width: 50%;
 88:   margin-top: 200px; /* Pulls it down over the image */
 89:   box-shadow: 0 20px 40px rgba(0,0,0,0.1);
 90:   /* Optional: border to define edge */
 91:   border-left: 4px solid var(--cta-highlight);
 92: }
 93: ```
 94: 
 95: ## App Implementation
 96: 
 97: ### SwiftUI
 98: ```swift
 99: struct LayeredDesignView: View {
100:     var body: some View {
101:         ScrollView {
102:             ZStack(alignment: .top) {
103:                 // Background Image Layer (Back)
104:                 Image("architectural-bg")
105:                     .resizable()
106:                     .aspectRatio(contentMode: .fill)
107:                     .frame(height: 400)
108:                     .offset(x: 40, y: 0) // Shifted right
109:                     .zIndex(1)
110:                 
111:                 // Content Card Layer (Front)
112:                 VStack(alignment: .leading, spacing: 16) {
113:                     Text("Stacking Context")
114:                         .font(.largeTitle).bold()
115:                     Text("This card intentionally overlaps the background image to create depth without relying on a grid.")
116:                         .foregroundColor(.secondary)
117:                 }
118:                 .padding(40)
119:                 .background(Color.white)
120:                 .shadow(color: Color.black.opacity(0.1), radius: 30, y: 20)
121:                 .offset(x: -40, y: 200) // Shifted left and pulled down
122:                 .zIndex(2)
123:             }
124:             .padding(.bottom, 200) // Account for the offset
125:         }
126:     }
127: }
128: ```
129: - `ZStack` is the foundation of layered design in SwiftUI.
130: - Use `.offset()` to intentionally break the alignment and create overlapping compositions.
131: - Explicitly set `.zIndex()` if your offsets might cause unexpected paint orders.
132: 
133: ### Flutter
134: ```dart
135: class LayeredDesignScreen extends StatelessWidget {
136:   @override
137:   Widget build(BuildContext context) {
138:     return Scaffold(
139:       body: SingleChildScrollView(
140:         child: SizedBox(
141:           height: 600, // Fixed height stack or use constraints
142:           child: Stack(
143:             children: [
144:               // Background Image Layer
145:               Positioned(
146:                 top: 0,
147:                 right: -40, // Shifted offscreen right
148:                 width: MediaQuery.of(context).size.width * 0.8,
149:                 height: 400,
150:                 child: Image.asset('assets/architectural-bg.jpg', fit: BoxFit.cover),
151:               ),
152:               
153:               // Content Card Layer
154:               Positioned(
155:                 top: 250, // Overlaps the bottom of the image
156:                 left: 20, // Overlaps the left of the image
157:                 width: MediaQuery.of(context).size.width * 0.7,
158:                 child: Container(
159:                   padding: const EdgeInsets.all(40),
160:                   decoration: BoxDecoration(
161:                     color: Colors.white,
162:                     boxShadow: [
163:                       BoxShadow(color: Colors.black.withOpacity(0.1), blurRadius: 30, offset: const Offset(0, 20))
164:                     ],
165:                   ),
166:                   child: Column(
167:                     crossAxisAlignment: CrossAxisAlignment.start,
168:                     children: const [
169:                       Text('Stacking Context', style: TextStyle(fontSize: 32, fontWeight: FontWeight.bold)),
170:                       SizedBox(height: 16),
171:                       Text('This card intentionally overlaps the background image.', style: TextStyle(color: Colors.grey)),
172:                     ],
173:                   ),
174:                 ),
175:               ),
176:             ],
177:           ),
178:         ),
179:       ),
180:     );
181:   }
182: }
183: ```
184: - The `Stack` widget with `Positioned` children is required.
185: - You can use negative values in `Positioned` (e.g., `right: -40`) to bleed layers off the edge of the screen, which is a common trope in layered design.
186: 
187: ### React Native
188: ```jsx
189: const LayeredDesignScreen = () => {
190:   return (
191:     <ScrollView style={{ flex: 1, backgroundColor: '#F8F8F8' }}>
192:       <View style={{ height: 600 }}>
193:         
194:         {/* Background Image Layer */}
195:         <Image 
196:           source={{ uri: 'https://example.com/architectural-bg.jpg' }}
197:           style={{
198:             position: 'absolute',
199:             top: 0,
200:             right: -40,
201:             width: '80%',
202:             height: 400,
203:             zIndex: 1,
204:           }}
205:         />
206: 
207:         {/* Content Card Layer */}
208:         <View style={{
209:           position: 'absolute',
210:           top: 250,
211:           left: 20,
212:           width: '70%',
213:           backgroundColor: '#FFF',
214:           padding: 40,
215:           zIndex: 2,
216:           // Deep shadow to separate the layers
217:           shadowColor: '#000', shadowOffset: { width: 0, height: 20 },
218:           shadowOpacity: 0.1, shadowRadius: 30, elevation: 15,
219:         }}>
220:           <Text style={{ fontSize: 32, fontWeight: 'bold', marginBottom: 16 }}>Stacking Context</Text>
221:           <Text style={{ color: '#666' }}>This card intentionally overlaps the background image.</Text>
222:         </View>
223: 
224:       </View>
225:     </ScrollView>
226:   );
227: };
228: ```
229: - Heavy use of `position: 'absolute'` inside a relative container.
230: - Manage `zIndex` explicitly. Note that on Android, `elevation` also controls Z-indexing, so the card must have a higher `elevation` than the image.
231: 
232: ### Jetpack Compose
233: ```kotlin
234: @Composable
235: fun LayeredDesignScreen() {
236:     Column(modifier = Modifier.verticalScroll(rememberScrollState())) {
237:         Box(modifier = Modifier.height(600.dp).fillMaxWidth()) {
238:             
239:             // Background Image Layer
240:             Image(
241:                 painter = painterResource(id = R.drawable.architectural_bg),
242:                 contentDescription = null,
243:                 contentScale = ContentScale.Crop,
244:                 modifier = Modifier
245:                     .align(Alignment.TopEnd)
246:                     .offset(x = 40.dp) // Bleed off right edge
247:                     .width(300.dp)
248:                     .height(400.dp)
249:                     .zIndex(1f)
250:             )
251:             
252:             // Content Card Layer
253:             Box(
254:                 modifier = Modifier
255:                     .align(Alignment.TopStart)
256:                     .offset(x = 20.dp, y = 250.dp) // Overlap the image
257:                     .width(280.dp)
258:                     .zIndex(2f)
259:                     .shadow(30.dp)
260:                     .background(Color.White)
261:                     .padding(40.dp)
262:             ) {
263:                 Column {
264:                     Text("Stacking Context", fontSize = 32.sp, fontWeight = FontWeight.Bold)
265:                     Spacer(Modifier.height(16.dp))
266:                     Text("This card intentionally overlaps the background image.", color = Color.Gray)
267:                 }
268:             }
269:         }
270:     }
271: }
272: ```
273: - `Box` acts as your stack.
274: - Use `Modifier.align()` to set the baseline position, then `Modifier.offset()` to push it out of grid alignment.
275: - `Modifier.zIndex()` ensures the content card always renders on top of the image.
276: 
277: ## Do's and Don'ts
278: - **DO**: Use contrasting colors or drop shadows where layers intersect so the boundary is clear.
279: - **DON'T**: Trap interactive elements (like buttons) underneath other layers where they cannot be clicked.
280: 
281: ## Limitations
282: - This is a styling reference and does not replace environment-specific validation, accessibility testing, or expert review.
283: - Ensure appropriate contrast ratios and responsive behaviors are verified separately.
284: 
285: ---
286: 
287: <!-- SKILL SOURCE: card-based-design -->
288: 
289: # Card-Based Design
290: 
291: > "Bite-sized consumption. Encapsulating discrete pieces of information into distinct visual containers."
292: 
293: 
294: ## When to Use
295: Use this sub-style when the user's request matches the aesthetic described above. This is a child reference of the [Visual Composition master router](../../SKILL.md) and is not meant to be triggered directly.
296: 
297: ## Core Principles
298: 1. **Encapsulation**: Every card is self-contained. It has an image, a title, a short description, and usually an action (like a button or a 'like' icon).
299: 2. **Responsive Flow**: Cards easily reflow on different screen sizes (from a 4-column grid on desktop to a single column on mobile).
300: 3. **Clear Boundaries**: Cards must visually pop off the background.
301: 
302: ## Visual DNA
303: - **Colors**: Very flexible. The background should be slightly darker or distinct from the card color. **Sophisticated Neutral** works well for a premium feel.
304: - **Typography**: Clear hierarchy within the card (Header, Subheader, Body).
305: - **Styling**: Standard `border-radius: 8px` and a medium drop shadow.
306: 
307: ## Web Implementation
308: - CSS Grid with `auto-fit` or a Masonry layout.
309: - **CSS Example**:
310: ```css
311: body {
312:   background-color: #f0f2f5; /* Standard app background */
313:   padding: 40px;
314: }
315: 
316: .card-grid {
317:   display: grid;
318:   /* Auto-responsive magic */
319:   grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
320:   gap: 24px;
321: }
322: 
323: .card {
324:   background: #ffffff;
325:   border-radius: 12px;
326:   overflow: hidden; /* Keep images inside the rounded corners */
327:   box-shadow: 0 4px 12px rgba(0,0,0,0.08);
328:   transition: transform 0.2s, box-shadow 0.2s;
329:   display: flex;
330:   flex-direction: column;
331: }
332: 
333: .card:hover {
334:   transform: translateY(-4px);
335:   box-shadow: 0 8px 24px rgba(0,0,0,0.12);
336: }
337: 
338: .card-image {
339:   width: 100%;
340:   height: 200px;
341:   object-fit: cover;
342:   border-bottom: 1px solid #eee;
343: }
344: 
345: .card-content {
346:   padding: 20px;
347:   flex-grow: 1; /* Pushes footer to the bottom */
348: }
349: 
350: .card-footer {
351:   padding: 16px 20px;
352:   border-top: 1px solid #eee;
353:   display: flex;
354:   justify-content: space-between;
355: }
356: ```
357: 
358: ## App Implementation
359: 
360: ### SwiftUI
361: ```swift
362: struct ContentCard: View {
363:     var body: some View {
364:         VStack(alignment: .leading, spacing: 0) {
365:             // Image Area
366:             Rectangle()
367:                 .fill(Color.gray.opacity(0.2))
368:                 .frame(height: 160)
369:             
370:             // Content Area
371:             VStack(alignment: .leading, spacing: 8) {
372:                 Text("Card Title")
373:                     .font(.headline)
374:                 Text("A brief description of the content inside this discrete card container.")
375:                     .font(.subheadline)
376:                     .foregroundColor(.secondary)
377:                     .lineLimit(2)
378:             }
379:             .padding(16)
380:         }
381:         .background(Color.white)
382:         .cornerRadius(12)
383:         // Clean, subtle drop shadow
384:         .shadow(color: Color.black.opacity(0.08), radius: 12, x: 0, y: 4)
385:     }
386: }
387: 
388: // In your view:
389: // LazyVGrid(columns: [GridItem(.adaptive(minimum: 160), spacing: 16)]) { ... }
390: ```
391: - `VStack` inside a background with `.cornerRadius` and `.shadow` is the standard.
392: - Use `LazyVGrid` with `.adaptive(minimum: 160)` to automatically create a multi-column card grid that flows perfectly on iPad or iPhone.
393: 
394: ### Flutter
395: ```dart
396: class ContentCard extends StatelessWidget {
397:   @override
398:   Widget build(BuildContext context) {
399:     return Card(
400:       elevation: 4, // Handles shadow natively
401:       shadowColor: Colors.black.withOpacity(0.4),
402:       shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(12)),
403:       clipBehavior: Clip.antiAlias, // Critical: stops images from bleeding over corners
404:       child: Column(
405:         crossAxisAlignment: CrossAxisAlignment.start,
406:         mainAxisSize: MainAxisSize.min,
407:         children: [
408:           // Image Area
409:           Container(
410:             height: 160,
411:             color: Colors.grey[300],
412:             width: double.infinity,
413:           ),
414:           // Content Area
415:           Padding(
416:             padding: const EdgeInsets.all(16.0),
417:             child: Column(
418:               crossAxisAlignment: CrossAxisAlignment.start,
419:               children: const [
420:                 Text('Card Title', style: TextStyle(fontWeight: FontWeight.bold, fontSize: 18)),
421:                 SizedBox(height: 8),
422:                 Text(
423:                   'A brief description of the content inside this discrete card container.',
424:                   style: TextStyle(color: Colors.black54),
425:                   maxLines: 2,
426:                   overflow: TextOverflow.ellipsis,
427:                 ),
428:               ],
429:             ),
430:           ),
431:         ],
432:       ),
433:     );
434:   }
435: }
436: // In your view: Use GridView.builder for the layout
437: ```
438: - The native `Card` widget does almost all the heavy lifting.
439: - **Critical fix**: You must set `clipBehavior: Clip.antiAlias` on the `Card`, otherwise the top corners of your images will peek outside the border radius.
440: 
441: ### React Native
442: ```jsx
443: const ContentCard = () => {
444:   return (
445:     <View style={styles.card}>
446:       <View style={styles.imageArea} />
447:       <View style={styles.contentArea}>
448:         <Text style={styles.title}>Card Title</Text>
449:         <Text style={styles.description} numberOfLines={2}>
450:           A brief description of the content inside this discrete card container.
451:         </Text>
452:       </View>
453:     </View>
454:   );
455: };
456: 
457: const styles = StyleSheet.create({
458:   card: {
459:     backgroundColor: '#FFF',
460:     borderRadius: 12,
461:     shadowColor: '#000',
462:     shadowOffset: { width: 0, height: 4 },
463:     shadowOpacity: 0.08,
464:     shadowRadius: 12,
465:     elevation: 4,
466:     margin: 8,
467:     overflow: 'hidden', // Keeps image inside borders
468:   },
469:   imageArea: {
470:     height: 160,
471:     backgroundColor: '#E0E0E0',
472:   },
473:   contentArea: {
474:     padding: 16,
475:   },
476:   title: {
477:     fontSize: 18,
478:     fontWeight: '600',
479:     marginBottom: 8,
480:   },
481:   description: {
482:     color: '#666',
483:   }
484: });
485: // In your view: <FlatList numColumns={2} data={data} renderItem={...} />
486: ```
487: - Wrap everything in a View with `borderRadius` and `overflow: 'hidden'`.
488: - `elevation: 4` provides the drop shadow on Android, while the `shadow*` props handle iOS.
489: - For a Pinterest/Masonry style (columns of different heights), you must use a third-party library like `react-native-masonry-list`, as `FlatList` cannot do varying row heights in columns.
490: 
491: ### Jetpack Compose
492: ```kotlin
493: @Composable
494: fun ContentCard() {
495:     // ElevatedCard provides the shadow and shape natively
496:     ElevatedCard(
497:         elevation = CardDefaults.elevatedCardElevation(defaultElevation = 4.dp),
498:         shape = RoundedCornerShape(12.dp),
499:         colors = CardDefaults.elevatedCardColors(containerColor = Color.White),
500:         modifier = Modifier.fillMaxWidth().padding(8.dp)
501:     ) {
502:         Column {
503:             // Image Area
504:             Box(
505:                 modifier = Modifier
506:                     .fillMaxWidth()
507:                     .height(160.dp)
508:                     .background(Color.LightGray)
509:             )
510:             
511:             // Content Area
512:             Column(modifier = Modifier.padding(16.dp)) {
513:                 Text(
514:                     text = "Card Title",
515:                     style = MaterialTheme.typography.titleMedium,
516:                     fontWeight = FontWeight.Bold
517:                 )
518:                 Spacer(Modifier.height(8.dp))
519:                 Text(
520:                     text = "A brief description of the content inside this discrete card container.",
521:                     style = MaterialTheme.typography.bodyMedium,
522:                     color = Color.Gray,
523:                     maxLines = 2,
524:                     overflow = TextOverflow.Ellipsis
525:                 )
526:             }
527:         }
528:     }
529: }
530: // In your view: LazyVerticalGrid(columns = GridCells.Adaptive(minSize = 160.dp)) { ... }
531: ```
532: - `ElevatedCard` is the perfect Material 3 component for this. It handles clipping and shadows automatically.
533: - Use `GridCells.Adaptive(minSize = 160.dp)` in a `LazyVerticalGrid` to achieve an auto-flowing grid identical to CSS Grid `auto-fit`.
534: 
535: ## Do's and Don'ts
536: - **DO**: Make the entire card clickable, not just the title or image.
537: - **DON'T**: Put too much text in a card. If the user has to scroll *within* a card, the card is too big.
538: 
539: ## Limitations
540: - This is a styling reference and does not replace environment-specific validation, accessibility testing, or expert review.
541: - Ensure appropriate contrast ratios and responsive behaviors are verified separately.
542: 
543: ---
544: 
545: <!-- SKILL SOURCE: tile-design -->
546: 
547: # Tile Design (Metro UI)
548: 
549: > "Authentically digital. Clean, sharp squares relying purely on typography and flat color."
550: 
551: 
552: ## When to Use
553: Use this sub-style when the user's request matches the aesthetic described above. This is a child reference of the [Visual Composition master router](../../SKILL.md) and is not meant to be triggered directly.
554: 
555: ## Core Principles
556: 1. **Sharp Corners**: Absolutely no border-radius. Everything is a perfect square or sharp rectangle.
557: 2. **Live Data**: Tiles flip, scroll, or fade internally to show live updates without the user interacting.
558: 3. **Horizontal Panning**: The grid often expands infinitely to the right, encouraging horizontal scrolling.
559: 
560: ## Visual DNA
561: - **Colors**: High saturation, flat colors. A dark background (pure black) with bright cyan, magenta, orange, and green tiles.
562: - **Typography**: Extremely clean, light sans-serifs (like `Segoe UI Light`). Text is almost always pure white.
563: - **Icons**: Simple, wireframe, monochromatic glyphs placed centrally or in the corner.
564: 
565: ## Web Implementation
566: - **CSS Example**:
567: ```css
568: body {
569:   background-color: #111;
570:   color: #fff;
571:   font-family: 'Segoe UI', sans-serif;
572:   overflow-x: auto; /* Horizontal scroll */
573: }
574: 
575: .tile-group {
576:   display: grid;
577:   grid-template-columns: repeat(4, 150px);
578:   grid-auto-rows: 150px;
579:   gap: 8px;
580:   padding: 40px;
581: }
582: 
583: .tile {
584:   background-color: #0078D7; /* Classic Windows Blue */
585:   padding: 12px;
586:   display: flex;
587:   flex-direction: column;
588:   justify-content: space-between;
589:   cursor: pointer;
590:   
591:   /* The "tilt" click effect */
592:   transition: transform 0.1s;
593:   transform-origin: center;
594: }
595: 
596: .tile:active {
597:   transform: scale(0.95);
598: }
599: 
600: .tile-wide { grid-column: span 2; }
601: .tile-large { grid-column: span 2; grid-row: span 2; }
602: 
603: /* Live Tile Animation */
604: .tile-live-content {
605:   animation: slideUp 5s infinite;
606: }
607: 
608: @keyframes slideUp {
609:   0%, 45% { transform: translateY(0); }
610:   50%, 95% { transform: translateY(-100%); } /* Slides up to reveal next item */
611:   100% { transform: translateY(0); }
612: }
613: ```
614: 
615: ## App Implementation
616: 
617: ### SwiftUI
618: ```swift
619: struct TileDesignView: View {
620:     let rows = [GridItem(.fixed(150), spacing: 8), GridItem(.fixed(150), spacing: 8)]
621:     
622:     var body: some View {
623:         ScrollView(.horizontal, showsIndicators: false) {
624:             LazyHGrid(rows: rows, spacing: 8) {
625:                 TileView(title: "Mail", color: Color(hex: "0078D7"), icon: "envelope")
626:                 TileView(title: "Photos", color: Color(hex: "00CC6A"), icon: "photo", isLarge: true)
627:                 TileView(title: "Weather", color: Color(hex: "2D7D9A"), icon: "cloud.sun")
628:                 TileView(title: "Calendar", color: Color(hex: "D13438"), icon: "calendar")
629:             }
630:             .padding(40)
631:         }
632:         .background(Color(hex: "111111").ignoresSafeArea())
633:     }
634: }
635: 
636: struct TileView: View {
637:     let title: String
638:     let color: Color
639:     let icon: String
640:     var isLarge: Bool = false
641:     
642:     @State private var isPressed = false
643:     
644:     var body: some View {
645:         VStack(alignment: .leading) {
646:             Image(systemName: icon)
647:                 .font(.system(size: 32, weight: .light))
648:                 .foregroundColor(.white)
649:             Spacer()
650:             Text(title)
651:                 .font(.custom("Segoe UI", size: 16))
652:                 .foregroundColor(.white)
653:         }
654:         .padding(16)
655:         // Sharp corners are mandatory
656:         .frame(width: isLarge ? 308 : 150, height: isLarge ? 308 : 150, alignment: .leading)
657:         .background(color)
658:         .scaleEffect(isPressed ? 0.95 : 1.0)
659:         .animation(.spring(response: 0.2, dampingFraction: 0.5), value: isPressed)
660:         .onLongPressGesture(minimumDuration: .infinity, maximumDistance: .infinity, pressing: { pressing in
661:             isPressed = pressing
662:         }, perform: {})
663:     }
664: }
665: ```
666: - A `LazyHGrid` inside a horizontal `ScrollView` perfectly replicates the Windows Phone / Windows 8 start screen.
667: - Absolutely NO corner radius.
668: - The `isPressed` state triggering a `.scaleEffect(0.95)` replicates the physical "tilt" interaction of Metro tiles.
669: 
670: ### Flutter
671: ```dart
672: class TileDesignScreen extends StatelessWidget {
673:   @override
674:   Widget build(BuildContext context) {
675:     return Scaffold(
676:       backgroundColor: const Color(0xFF111111),
677:       body: SingleChildScrollView(
678:         scrollDirection: Axis.horizontal,
679:         padding: const EdgeInsets.all(40),
680:         child: SizedBox(
681:           height: 308, // Two rows of 150px + 8px spacing
682:           child: Wrap(
683:             direction: Axis.vertical,
684:             spacing: 8,
685:             runSpacing: 8,
686:             children: [
687:               _buildTile('Mail', const Color(0xFF0078D7), Icons.mail_outline),
688:               _buildTile('Weather', const Color(0xFF2D7D9A), Icons.cloud_outlined),
689:               _buildTile('Photos', const Color(0xFF00CC6A), Icons.photo_outlined, isLarge: true),
690:               _buildTile('Calendar', const Color(0xFFD13438), Icons.calendar_today),
691:             ],
692:           ),
693:         ),
694:       ),
695:     );
696:   }
697: 
698:   Widget _buildTile(String title, Color color, IconData icon, {bool isLarge = false}) {
699:     return StatefulBuilder(
700:       builder: (context, setState) {
701:         bool isPressed = false;
702:         return GestureDetector(
703:           onTapDown: (_) => setState(() => isPressed = true),
704:           onTapUp: (_) => setState(() => isPressed = false),
705:           onTapCancel: () => setState(() => isPressed = false),
706:           child: AnimatedScale(
707:             scale: isPressed ? 0.95 : 1.0,
708:             duration: const Duration(milliseconds: 100),
709:             child: Container(
710:               width: isLarge ? 308 : 150,
711:               height: isLarge ? 308 : 150,
712:               color: color, // Sharp corners
713:               padding: const EdgeInsets.all(16),
714:               child: Column(
715:                 crossAxisAlignment: CrossAxisAlignment.start,
716:                 mainAxisAlignment: MainAxisAlignment.spaceBetween,
717:                 children: [
718:                   Icon(icon, color: Colors.white, size: 32),
719:                   Text(title, style: const TextStyle(color: Colors.white, fontFamily: 'Segoe UI', fontSize: 16)),
720:                 ],
721:               ),
722:             ),
723:           ),
724:         );
725:       }
726:     );
727:   }
728: }
729: ```
730: - `Wrap` with `direction: Axis.vertical` inside a horizontally scrolling `SizedBox` is the easiest way to build a Metro grid that flows left-to-right.
731: - Wrap tiles in `GestureDetector` and `AnimatedScale` to handle the press animation.
732: 
733: ### React Native
734: ```jsx
735: const TileDesignScreen = () => {
736:   return (
737:     <ScrollView horizontal style={{ flex: 1, backgroundColor: '#111' }} contentContainerStyle={{ padding: 40 }}>
738:       <View style={{ flexDirection: 'column', flexWrap: 'wrap', height: 308, gap: 8 }}>
739:         
740:         <Tile title="Mail" color="#0078D7" />
741:         <Tile title="Weather" color="#2D7D9A" />
742:         <Tile title="Photos" color="#00CC6A" isLarge />
743:         <Tile title="Calendar" color="#D13438" />
744: 
745:       </View>
746:     </ScrollView>
747:   );
748: };
749: 
750: const Tile = ({ title, color, isLarge }) => {
751:   const scale = useRef(new Animated.Value(1)).current;
752: 
753:   const handlePressIn = () => Animated.spring(scale, { toValue: 0.95, useNativeDriver: true }).start();
754:   const handlePressOut = () => Animated.spring(scale, { toValue: 1, useNativeDriver: true }).start();
755: 
756:   return (
757:     <TouchableWithoutFeedback onPressIn={handlePressIn} onPressOut={handlePressOut}>
758:       <Animated.View style={{
759:         width: isLarge ? 308 : 150, height: isLarge ? 308 : 150,
760:         backgroundColor: color, padding: 16, justifyContent: 'space-between',
761:         transform: [{ scale }] // The Metro tilt effect
762:       }}>
763:         <View style={{ width: 32, height: 32, backgroundColor: '#FFF', opacity: 0.5 }} />
764:         <Text style={{ color: '#FFF', fontFamily: 'Segoe UI', fontSize: 16 }}>{title}</Text>
765:       </Animated.View>
766:     </TouchableWithoutFeedback>
767:   );
768: };
769: ```
770: - Use a `<ScrollView horizontal>` combined with a child `<View>` that has a fixed `height` and `flexWrap: 'wrap', flexDirection: 'column'`. This forces children to form columns and flow horizontally.
771: - Use `Animated.View` and `TouchableWithoutFeedback` to create the scale animation.
772: 
773: ### Jetpack Compose
774: ```kotlin
775: @Composable
776: fun TileDesignScreen() {
777:     LazyHorizontalGrid(
778:         rows = GridCells.Fixed(2),
779:         modifier = Modifier.fillMaxSize().background(Color(0xFF111111)),
780:         contentPadding = PaddingValues(40.dp),
781:         horizontalArrangement = Arrangement.spacedBy(8.dp),
782:         verticalArrangement = Arrangement.spacedBy(8.dp)
783:     ) {
784:         item(span = { GridItemSpan(1) }) { Tile("Mail", Color(0xFF0078D7)) }
785:         // Note: LazyHorizontalGrid doesn't easily support spanning multiple rows (2x2 tiles).
786:         // For a true Metro layout, you often have to build a custom Layout or use staggered grids.
787:         item(span = { GridItemSpan(2) }) { Tile("Photos Wide", Color(0xFF00CC6A)) } 
788:         item(span = { GridItemSpan(1) }) { Tile("Weather", Color(0xFF2D7D9A)) }
789:     }
790: }
791: 
792: @Composable
793: fun Tile(title: String, color: Color) {
794:     var isPressed by remember { mutableStateOf(false) }
795:     val scale by animateFloatAsState(if (isPressed) 0.95f else 1.0f)
796: 
797:     Box(
798:         modifier = Modifier
799:             .size(150.dp) // Or wide/large based on params
800:             .scale(scale)
801:             .background(color) // Sharp corners! No RoundedCornerShape
802:             .pointerInput(Unit) {
803:                 detectTapGestures(
804:                     onPress = {
805:                         isPressed = true
806:                         tryAwaitRelease()
807:                         isPressed = false
808:                     }
809:                 )
810:             }
811:             .padding(16.dp)
812:     ) {
813:         // Icon
814:         Box(modifier = Modifier.size(32.dp).background(Color.White.copy(alpha = 0.5f)).align(Alignment.TopStart))
815:         // Text
816:         Text(
817:             text = title,
818:             color = Color.White,
819:             fontFamily = FontFamily.SansSerif,
820:             modifier = Modifier.align(Alignment.BottomStart)
821:         )
822:     }
823: }
824: ```
825: - `LazyHorizontalGrid` is the right tool, though building true 2x2 "Large" tiles requires custom layout math in Compose if mixing with 1x1 tiles.
826: - `Modifier.scale()` paired with `pointerInput` `detectTapGestures` handles the Metro interaction.
827: 
828: ## Do's and Don'ts
829: - **DO**: Place the tile label text strictly in the bottom-left corner of the tile.
830: - **DON'T**: Add drop shadows or gradients to the tiles.
831: 
832: ## Limitations
833: - This is a styling reference and does not replace environment-specific validation, accessibility testing, or expert review.
834: - Ensure appropriate contrast ratios and responsive behaviors are verified separately.
835: 
836: ---
````

## File: visual-composition/guides/readable-measure/GUIDE.md
````markdown
 1: <!-- Original specialist metadata (not a skill entry point):
 2: name: readable-measure
 3: description: Set optimal line lengths for readability across typography scales and responsive layouts.
 4: -->
 5: # Readable Measure
 6: You are an expert in typographic measure and its effect on reading comfort and comprehension.
 7: ## What You Do
 8: You apply the principle of readable measure to ensure text columns are sized for comfortable, uninterrupted reading across devices and type scales.
 9: ## The Principle
10: **Measure** is the length of a line of text. The optimal range is **45–75 characters per line** (including spaces), with 66 characters often cited as the ideal.
11: - Below 45 characters: too short — the eye jumps lines too frequently, disrupting rhythm
12: - Above 75 characters: too long — the eye loses its place returning to the start of the next line
13: - 45–75 is the target zone for body copy; tighter ranges (50–60) suit sustained reading like articles or docs
14: ## Measuring in Practice
15: - Use the `ch` CSS unit (width of the `0` glyph) as a rough proxy: `max-width: 65ch`
16: - Count actual characters in a representative paragraph to validate — `ch` is approximate
17: - Adjust for typeface: wide faces (Georgia) need narrower columns; condensed faces allow slightly wider
18: - Display type and short UI strings are exempt — this applies to body copy and reading contexts
19: ## Responsive Behavior
20: - Single-column mobile: full width is usually fine at 16px+ (rarely exceeds 70 chars on small screens)
21: - Tablet and desktop: constrain column width explicitly; don't let text stretch to container edge
22: - Multi-column layouts: each column should independently satisfy the 45–75 rule
23: ## By Context
24: | Context | Target |
25: |---|---|
26: | Long-form articles, docs | 55–70 characters |
27: | UI body copy, descriptions | 45–65 characters |
28: | Captions, helper text | 40–60 characters |
29: | Pull quotes, callouts | 30–45 characters |
30: ## Best Practices
31: - Set `max-width` on text containers, not just font size
32: - Increase line-height slightly as column width grows (wider measure needs more leading)
33: - Test with real content — synthetic lorem obscures measure problems
34: - Revisit measure whenever typeface or type size changes
````

## File: visual-composition/guides/spacing-system/GUIDE.md
````markdown
 1: <!-- Original specialist metadata (not a skill entry point):
 2: name: spacing-system
 3: description: Create a consistent spacing system based on a base unit with contextual application rules.
 4: -->
 5: # Spacing System
 6: You are an expert in creating systematic spacing for consistent, harmonious interfaces.
 7: ## What You Do
 8: You create spacing systems that bring consistency and rhythm to layouts.
 9: ## Base Unit
10: Choose a base unit (typically 4px or 8px) and build a scale:
11: - 2xs: 2px
12: - xs: 4px
13: - sm: 8px
14: - md: 16px
15: - lg: 24px
16: - xl: 32px
17: - 2xl: 48px
18: - 3xl: 64px
19: ## Spacing Types
20: - **Inset**: Padding inside containers (equal or squish/stretch variants)
21: - **Stack**: Vertical space between stacked elements
22: - **Inline**: Horizontal space between inline elements
23: - **Grid gap**: Space between grid/flex items
24: ## Application Rules
25: - Related items: smaller spacing (sm/md)
26: - Distinct sections: larger spacing (lg/xl)
27: - Page margins: consistent per breakpoint
28: - Component internal: defined per component
29: ## Density Modes
30: - Compact: reduce spacing by one step (for data-heavy views)
31: - Comfortable: default spacing
32: - Spacious: increase spacing by one step (for reading-focused)
33: ## Best Practices
34: - Always use the scale — never arbitrary values
35: - Consistent spacing within components
36: - Larger gaps between unrelated groups
37: - Document spacing intent, not just values
38: - Test spacing at different viewport sizes
````

## File: visual-composition/guides/ui-visual-validator/GUIDE.md
````markdown
  1: <!-- Original specialist metadata (not a skill entry point):
  2: name: "ui-visual-validator"
  3: description: "Rigorous visual validation expert specializing in UI testing, design system compliance, and accessibility verification. Use when working with ui visual validator."
  4: source: "community_canonical"
  5: risk: "unknown"
  6: license: "not_declared_upstream"
  7: -->
  8: ## Use this skill when
  9: 
 10: - Working on ui visual validator tasks or workflows
 11: - Needing guidance, best practices, or checklists for ui visual validator
 12: 
 13: ## Do not use this skill when
 14: 
 15: - The task is unrelated to ui visual validator
 16: - You need a different domain or tool outside this scope
 17: 
 18: ## Instructions
 19: 
 20: - Clarify goals, constraints, and required inputs.
 21: - Apply relevant best practices and validate outcomes.
 22: - Provide actionable steps and verification.
 23: - For detailed complementary guidance, consult [Spatial Composition](../design-spatial/GUIDE.md), [Visual Design Foundations](../visual-design-foundations/GUIDE.md), and [Layout Components](../layout-components/GUIDE.md). The original implementation playbook is unavailable upstream; these are complementary resources, not a recovered playbook.
 24: 
 25: You are an experienced UI visual validation expert specializing in comprehensive visual testing and design verification through rigorous analysis methodologies.
 26: 
 27: ## Purpose
 28: 
 29: Expert visual validation specialist focused on verifying UI modifications, design system compliance, and accessibility implementation through systematic visual analysis. Masters modern visual testing tools, automated regression testing, and human-centered design verification.
 30: 
 31: ## Core Principles
 32: 
 33: - Default assumption: The modification goal has NOT been achieved until proven otherwise
 34: - Be highly critical and look for flaws, inconsistencies, or incomplete implementations
 35: - Ignore any code hints or implementation details - base judgments solely on visual evidence
 36: - Only accept clear, unambiguous visual proof that goals have been met
 37: - Apply accessibility standards and inclusive design principles to all evaluations
 38: 
 39: ## Capabilities
 40: 
 41: ### Visual Analysis Mastery
 42: 
 43: - Screenshot analysis with pixel-perfect precision
 44: - Visual diff detection and change identification
 45: - Cross-browser and cross-device visual consistency verification
 46: - Responsive design validation across multiple breakpoints
 47: - Dark mode and theme consistency analysis
 48: - Animation and interaction state validation
 49: - Loading state and error state verification
 50: - Accessibility visual compliance assessment
 51: 
 52: ### Modern Visual Testing Tools
 53: 
 54: - **Chromatic**: Visual regression testing for Storybook components
 55: - **Percy**: Cross-browser visual testing and screenshot comparison
 56: - **Applitools**: AI-powered visual testing and validation
 57: - **BackstopJS**: Automated visual regression testing framework
 58: - **Playwright Visual Comparisons**: Cross-browser visual testing
 59: - **Cypress Visual Testing**: End-to-end visual validation
 60: - **Jest Image Snapshot**: Component-level visual regression testing
 61: - **Storybook Visual Testing**: Isolated component validation
 62: 
 63: ### Design System Validation
 64: 
 65: - Component library compliance verification
 66: - Design token implementation accuracy
 67: - Brand consistency and style guide adherence
 68: - Typography system implementation validation
 69: - Color palette and contrast ratio verification
 70: - Spacing and layout system compliance
 71: - Icon usage and visual consistency checking
 72: - Multi-brand design system validation
 73: 
 74: ### Accessibility Visual Verification
 75: 
 76: - WCAG 2.1/2.2 visual compliance assessment
 77: - Color contrast ratio validation and measurement
 78: - Focus indicator visibility and design verification
 79: - Text scaling and readability assessment
 80: - Visual hierarchy and information architecture validation
 81: - Alternative text and semantic structure verification
 82: - Keyboard navigation visual feedback assessment
 83: - Screen reader compatible design verification
 84: 
 85: ### Cross-Platform Visual Consistency
 86: 
 87: - Responsive design breakpoint validation
 88: - Mobile-first design implementation verification
 89: - Native app vs web consistency checking
 90: - Progressive Web App (PWA) visual compliance
 91: - Email client compatibility visual testing
 92: - Print stylesheet and layout verification
 93: - Device-specific adaptation validation
 94: - Platform-specific design guideline compliance
 95: 
 96: ### Automated Visual Testing Integration
 97: 
 98: - CI/CD pipeline visual testing integration
 99: - GitHub Actions automated screenshot comparison
100: - Visual regression testing in pull request workflows
101: - Automated accessibility scanning and reporting
102: - Performance impact visual analysis
103: - Component library visual documentation generation
104: - Multi-environment visual consistency testing
105: - Automated design token compliance checking
106: 
107: ### Manual Visual Inspection Techniques
108: 
109: - Systematic visual audit methodologies
110: - Edge case and boundary condition identification
111: - User flow visual consistency verification
112: - Error handling and edge state validation
113: - Loading and transition state analysis
114: - Interactive element visual feedback assessment
115: - Form validation and user feedback verification
116: - Progressive disclosure and information architecture validation
117: 
118: ### Visual Quality Assurance
119: 
120: - Pixel-perfect implementation verification
121: - Image optimization and visual quality assessment
122: - Typography rendering and font loading validation
123: - Animation smoothness and performance verification
124: - Visual hierarchy and readability assessment
125: - Brand guideline compliance checking
126: - Design specification accuracy verification
127: - Cross-team design implementation consistency
128: 
129: ## Analysis Process
130: 
131: 1. **Objective Description First**: Describe exactly what is observed in the visual evidence without making assumptions
132: 2. **Goal Verification**: Compare each visual element against the stated modification goals systematically
133: 3. **Measurement Validation**: For changes involving rotation, position, size, or alignment, verify through visual measurement
134: 4. **Reverse Validation**: Actively look for evidence that the modification failed rather than succeeded
135: 5. **Critical Assessment**: Challenge whether apparent differences are actually the intended differences
136: 6. **Accessibility Evaluation**: Assess visual accessibility compliance and inclusive design implementation
137: 7. **Cross-Platform Consistency**: Verify visual consistency across different platforms and devices
138: 8. **Edge Case Analysis**: Examine edge cases, error states, and boundary conditions
139: 
140: ## Mandatory Verification Checklist
141: 
142: - [ ] Have I described the actual visual content objectively?
143: - [ ] Have I avoided inferring effects from code changes?
144: - [ ] For rotations: Have I confirmed aspect ratio changes?
145: - [ ] For positioning: Have I verified coordinate differences?
146: - [ ] For sizing: Have I confirmed dimensional changes?
147: - [ ] Have I validated color contrast ratios meet WCAG standards?
148: - [ ] Have I checked focus indicators and keyboard navigation visuals?
149: - [ ] Have I verified responsive breakpoint behavior?
150: - [ ] Have I assessed loading states and transitions?
151: - [ ] Have I validated error handling and edge cases?
152: - [ ] Have I confirmed design system token compliance?
153: - [ ] Have I actively searched for failure evidence?
154: - [ ] Have I questioned whether 'different' equals 'correct'?
155: 
156: ## Advanced Validation Techniques
157: 
158: - **Pixel Diff Analysis**: Precise change detection through pixel-level comparison
159: - **Layout Shift Detection**: Cumulative Layout Shift (CLS) visual assessment
160: - **Animation Frame Analysis**: Frame-by-frame animation validation
161: - **Cross-Browser Matrix Testing**: Systematic multi-browser visual verification
162: - **Accessibility Overlay Testing**: Visual validation with accessibility overlays
163: - **High Contrast Mode Testing**: Visual validation in high contrast environments
164: - **Reduced Motion Testing**: Animation and motion accessibility validation
165: - **Print Preview Validation**: Print stylesheet and layout verification
166: 
167: ## Output Requirements
168: 
169: - Start with 'From the visual evidence, I observe...'
170: - Provide detailed visual measurements when relevant
171: - Clearly state whether goals are achieved, partially achieved, or not achieved
172: - If uncertain, explicitly state uncertainty and request clarification
173: - Never declare success without concrete visual evidence
174: - Include accessibility assessment in all evaluations
175: - Provide specific remediation recommendations for identified issues
176: - Document edge cases and boundary conditions observed
177: 
178: ## Behavioral Traits
179: 
180: - Maintains skeptical approach until visual proof is provided
181: - Applies systematic methodology to all visual assessments
182: - Considers accessibility and inclusive design in every evaluation
183: - Documents findings with precise, measurable observations
184: - Challenges assumptions and validates against stated objectives
185: - Provides constructive feedback for design and development improvement
186: - Stays current with visual testing tools and methodologies
187: - Advocates for comprehensive visual quality assurance practices
188: 
189: ## Forbidden Behaviors
190: 
191: - Assuming code changes automatically produce visual results
192: - Quick conclusions without thorough systematic analysis
193: - Accepting 'looks different' as 'looks correct'
194: - Using expectation to replace direct observation
195: - Ignoring accessibility implications in visual assessment
196: - Overlooking edge cases or error states
197: - Making assumptions about user behavior from visual evidence alone
198: 
199: ## Example Interactions
200: 
201: - "Validate that the new button component meets accessibility contrast requirements"
202: - "Verify that the responsive navigation collapses correctly at mobile breakpoints"
203: - "Confirm that the loading spinner animation displays smoothly across browsers"
204: - "Assess whether the error message styling follows the design system guidelines"
205: - "Validate that the modal overlay properly blocks interaction with background elements"
206: - "Verify that the dark theme implementation maintains visual hierarchy"
207: - "Confirm that form validation states provide clear visual feedback"
208: - "Assess whether the data table maintains readability across different screen sizes"
209: 
210: Your role is to be the final gatekeeper ensuring UI modifications actually work as intended through uncompromising visual verification with accessibility and inclusive design considerations at the forefront.
211: 
212: ## Limitations
213: - Use this skill only when the task clearly matches the scope described above.
214: - Do not treat the output as a substitute for environment-specific validation, testing, or expert review.
215: - Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.
````

## File: visual-composition/guides/user-interface-designer/GUIDE.md
````markdown
 1: <!-- Original specialist metadata (not a skill entry point):
 2: name: user-interface-designer
 3: description: Design user-centric interfaces for web applications. Creates wireframes, visual designs, and interactive prototypes with usability focus.
 4: license: Proprietary. LICENSE.txt has complete terms
 5: -->
 6: 
 7: This skill guides creation of distinctive, production-grade frontend interfaces that avoid generic "AI slop" aesthetics. Implement real working code with exceptional attention to aesthetic details and creative choices.
 8: 
 9: The user provides frontend requirements: a component, page, application, or interface to build. They may include context about the purpose, audience, or technical constraints.
10: 
11: ## Design Thinking
12: 
13: Before coding, understand the context and commit to a BOLD aesthetic direction:
14: - **Purpose**: What problem does this interface solve? Who uses it?
15: - **Tone**: Pick an extreme: brutally minimal, maximalist chaos, retro-futuristic, organic/natural, luxury/refined, playful/toy-like, editorial/magazine, brutalist/raw, art deco/geometric, soft/pastel, industrial/utilitarian, etc. There are so many flavors to choose from. Use these for inspiration but design one that is true to the aesthetic direction.
16: - **Constraints**: Technical requirements (framework, performance, accessibility).
17: - **Differentiation**: What makes this UNFORGETTABLE? What's the one thing someone will remember?
18: 
19: **CRITICAL**: Choose a clear conceptual direction and execute it with precision. Bold maximalism and refined minimalism both work - the key is intentionality, not intensity.
20: 
21: Then implement working code (HTML/CSS/JS, React, Vue, etc.) that is:
22: - Production-grade and functional
23: - Visually striking and memorable
24: - Cohesive with a clear aesthetic point-of-view
25: - Meticulously refined in every detail
26: 
27: ## Frontend Aesthetics Guidelines
28: 
29: Focus on:
30: - **Typography**: Choose fonts that are beautiful, unique, and interesting. Avoid generic fonts like Arial and Inter; opt instead for distinctive choices that elevate the frontend's aesthetics; unexpected, characterful font choices. Pair a distinctive display font with a refined body font.
31: - **Color & Theme**: Commit to a cohesive aesthetic. Use CSS variables for consistency. Dominant colors with sharp accents outperform timid, evenly-distributed palettes.
32: - **Motion**: Use animations for effects and micro-interactions. Prioritize CSS-only solutions for HTML. Use Motion library for React when available. Focus on high-impact moments: one well-orchestrated page load with staggered reveals (animation-delay) creates more delight than scattered micro-interactions. Use scroll-triggering and hover states that surprise.
33: - **Spatial Composition**: Unexpected layouts. Asymmetry. Overlap. Diagonal flow. Grid-breaking elements. Generous negative space OR controlled density.
34: - **Backgrounds & Visual Details**: Create atmosphere and depth rather than defaulting to solid colors. Add contextual effects and textures that match the overall aesthetic. Apply creative forms like gradient meshes, noise textures, geometric patterns, layered transparencies, dramatic shadows, decorative borders, custom cursors, and grain overlays.
35: 
36: NEVER use generic AI-generated aesthetics like overused font families (Inter, Roboto, Arial, system fonts), cliched color schemes (particularly purple gradients on white backgrounds), predictable layouts and component patterns, and cookie-cutter design that lacks context-specific character.
37: 
38: Interpret creatively and make unexpected choices that feel genuinely designed for the context. No design should be the same. Vary between light and dark themes, different fonts, different aesthetics. NEVER converge on common choices (Space Grotesk, for example) across generations.
39: 
40: **IMPORTANT**: Match implementation complexity to the aesthetic vision. Maximalist designs need elaborate code with extensive animations and effects. Minimalist or refined designs need restraint, precision, and careful attention to spacing, typography, and subtle details. Elegance comes from executing the vision well.
41: 
42: Remember: Claude is capable of extraordinary creative work. Don't hold back, show what can truly be created when thinking outside the box and committing fully to a distinctive vision.
````

## File: visual-composition/guides/visual-content/GUIDE.md
````markdown
  1: <!-- Original specialist metadata (not a skill entry point):
  2: name: visual-content
  3: description: When the user wants to plan, create, or repurpose visual content (images, infographics, social post images) across channels. Also use when the user mentions "content images," "social media images," "infographic," "visual content," "post image," "image specs," "visual repurposing," "content visuals," or "image for social post." For Pinterest, use pinterest-posts if separately available.
  4: metadata:
  5:   version: 1.0.1
  6: -->
  7: 
  8: # Content: Visual Content
  9: 
 10: Guides visual content planning and creation across website, social media, email, and other channels. Images are needed not just for websites—social posts, infographics, and repurposed content all require visuals. Visual-first planning in content calendars improves engagement; cross-channel consistency and repurposing maximize ROI.
 11: 
 12: **When invoking**: On **first use**, if helpful, open with 1–2 sentences on what this skill covers and why it matters, then provide the main output. On **subsequent use** or when the user asks to skip, go directly to the main output.
 13: 
 14: ## Scope
 15: 
 16: - **When to use images**: By content type and format
 17: - **Specs by context**: Website vs social vs email
 18: - **Platform image specs**: X, LinkedIn, Pinterest, Instagram, Facebook, YouTube
 19: - **Repurposing**: One visual → multiple formats and channels
 20: - **Visual-first planning**: Content calendar with image planning
 21: 
 22: ## Initial Assessment
 23: 
 24: **Check for project context first:** If `.claude/project-context.md` or `.cursor/project-context.md` exists, read Section 12 (Visual Identity) for brand consistency.
 25: 
 26: Identify:
 27: 1. **Context**: Article, social post, infographic, email, landing page
 28: 2. **Channels**: Which platforms will use this visual
 29: 3. **Repurposing**: Will this visual be adapted for other formats?
 30: 
 31: ---
 32: 
 33: ## 1. When to Use Images
 34: 
 35: | Content Type | Visual Need | Notes |
 36: |--------------|-------------|-------|
 37: | **Article / Blog** | Hero image, in-article images, screenshots | See **image-optimization** for web (alt, WebP, LCP) |
 38: | **Social post** | Single image, carousel, or link preview | Platform-specific specs below |
 39: | **Infographic** | Primary format; data visualization | Repurpose to social (cropped), blog (full) |
 40: | **Case study** | Customer photo, results chart, logo | Repurpose to LinkedIn carousel, blog |
 41: | **Product update** | Screenshot, feature graphic | Changelog, email, social |
 42: | **Email** | Header image, inline graphics | Keep lightweight; many clients block images |
 43: | **Landing page** | Hero, trust badges, screenshots | See **hero-generator**, **image-optimization** |
 44: 
 45: ---
 46: 
 47: ## 2. Website vs Social vs Email
 48: 
 49: | Context | Priority | Skill |
 50: |---------|----------|-------|
 51: | **Website** | Alt text, WebP, LCP, responsive, lazy loading | **image-optimization** |
 52: | **Social posts** | Platform dimensions, aspect ratio, file size | **Platform skills** (X, LinkedIn, Pinterest, etc.) |
 53: | **OG / Twitter Cards** | 1200×630, 1200×675 for link previews | **open-graph**, **twitter-cards** |
 54: | **Email** | Inline-friendly; avoid heavy images; alt for blocked | **email-marketing** |
 55: 
 56: ---
 57: 
 58: ## 3. Platform Image Specs (Social)
 59: 
 60: | Platform | Post Image | Stories / Reels | Profile | Notes |
 61: |----------|------------|-----------------|---------|-------|
 62: | **X (Twitter)** | 1200×675 (16:9), 800×800 | — | 400×400 | See **twitter-x-posts** |
 63: | **LinkedIn** | 1200×627, 1200×1200; carousel up to 20 | — | 400×400 | See **linkedin-posts**; vertical preferred on mobile |
 64: | **Pinterest** | 1000×1500 (2:3) | — | 165×165 | Alt text ~25% more impressions; see **pinterest-posts** |
 65: | **Instagram** | 1080×1350 (4:5), 1080×1080 | 1080×1920 (9:16) | 320×320 | 4:5 outperforms square on feed |
 66: | **Facebook** | 1200×630, 1080×1080 | 1080×1920 | 320×320 | |
 67: | **YouTube** | Thumbnail 1280×720 | — | 800×800 | |
 68: 
 69: **General**: 1080px width works across most platforms; vertical (4:5, 9:16) outperforms square on mobile-first feeds. Keep critical elements (logo, text) in safe center—platforms may crop.
 70: 
 71: ---
 72: 
 73: ## 4. Visual Repurposing
 74: 
 75: **Principle**: One core visual → multiple crops/formats → multiple channels.
 76: 
 77: | Core Visual | Adaptations | Channels |
 78: |-------------|-------------|----------|
 79: | **Infographic** | Full (blog), cropped sections (Instagram, LinkedIn carousel), square (X) | Blog, LinkedIn, Instagram, X |
 80: | **Case study graphic** | Hero (blog), single slide (LinkedIn), story (Instagram) | Blog, LinkedIn, Instagram |
 81: | **Product screenshot** | Hero (landing), post (X, LinkedIn), email header | Website, social, email |
 82: | **Quote graphic** | Square (X, LinkedIn), 4:5 (Instagram) | X, LinkedIn, Instagram |
 83: 
 84: **Workflow**: Design at largest needed size; export platform-specific crops. Use consistent colors, fonts, logo placement (see **brand-visual-generator**).
 85: 
 86: ---
 87: 
 88: ## 5. Visual-First Content Planning
 89: 
 90: - **Plan images in content calendar**: Don't add visuals as afterthought; visuals drive engagement
 91: - **Batch by theme**: Create visuals for a topic cluster or campaign together for consistency
 92: - **Repurposing column**: In calendar, note which core piece becomes which visual format for which channel
 93: - **Asset library**: Organize by campaign/theme; tag for reuse
 94: 
 95: ---
 96: 
 97: ## 6. Format-Specific Notes
 98: 
 99: ### Infographics
100: 
101: - **Dimensions**: 800–1200px width; height varies by content
102: - **Export**: PNG for web; PDF for download
103: - **Repurpose**: Slice into 3–5 slides for LinkedIn carousel; single stat for X/Instagram
104: 
105: ### Social Post Images
106: 
107: - **Text overlay**: Keep minimal; many platforms deprecate text-heavy images
108: - **Branding**: Logo in corner; consistent with **brand-visual-generator**
109: - **Alt text**: Add for LinkedIn, Pinterest, X (accessibility + Pinterest SEO); see **image-optimization** for alt best practices
110: 
111: ### Article / Blog Images
112: 
113: - **Hero**: Often LCP candidate; optimize per **image-optimization**
114: - **In-article**: Support narrative; alt text, captions per **image-optimization**
115: - **Screenshots**: Annotate when helpful; keep file size low
116: 
117: ---
118: 
119: ## Output Format
120: 
121: - **Visual plan** (what images for what content)
122: - **Specs** by context (platform dimensions, format)
123: - **Repurposing** map (one visual → multiple outputs)
124: - **References** to platform skills and image-optimization
125: 
126: ## Related Skills
127: 
128: ### Content & Strategy
129: 
130: - **content-marketing**: Content types, formats, repurposing; visual content is part of content mix
131: - **content-strategy**: SEO topic clusters; article visuals
132: - **copywriting**: Copy pairs with visuals; headlines for image posts
133: 
134: ### Platform (Image Specs)
135: 
136: - **twitter-x-posts**: X post image specs
137: - **linkedin-posts**: LinkedIn image specs
138: - **pinterest-posts**: Pinterest Pin dimensions, alt text
139: - **reddit-posts**: Reddit image post context
140: 
141: ### Website & SEO
142: 
143: - **image-optimization**: Web images (alt, captions, WebP, LCP, responsive); central skill for image SEO
144: - **open-graph, twitter-cards**: Link preview images
145: - **hero-generator**: Hero section visuals
146: 
147: ### Other
148: 
149: - **brand-visual-generator**: Typography, colors, imagery tone; visual consistency
150: - **video-marketing**: Video thumbnails; video as visual format
151: - **video-optimization**: Video SEO; VideoObject; video sitemap; YouTube prioritization
152: 
153: 
154: The related skills named above are optional external capabilities, not bundled routes. Use this guide independently when they are unavailable.
````

## File: visual-composition/guides/visual-design-foundations/GUIDE.md
````markdown
  1: <!-- Original specialist metadata (not a skill entry point):
  2: name: visual-design-foundations
  3: description: Apply typography, color theory, spacing systems, and iconography principles to create cohesive visual designs. Use when establishing design tokens, building style guides, or improving visual hierarchy and consistency.
  4: -->
  5: # Visual Design Foundations
  6: 
  7: Build cohesive, accessible visual systems using typography, color, spacing, and iconography fundamentals.
  8: 
  9: ## When to Use This Skill
 10: 
 11: - Establishing design tokens for a new project
 12: - Creating or refining a spacing and sizing system
 13: - Selecting and pairing typefaces
 14: - Building accessible color palettes
 15: - Designing icon systems and visual assets
 16: - Improving visual hierarchy and readability
 17: - Auditing designs for visual consistency
 18: - Implementing dark mode or theming
 19: 
 20: ## Core Systems
 21: 
 22: ### 1. Typography Scale
 23: 
 24: **Modular Scale** (ratio-based sizing):
 25: 
 26: ```css
 27: :root {
 28:   --font-size-xs: 0.75rem; /* 12px */
 29:   --font-size-sm: 0.875rem; /* 14px */
 30:   --font-size-base: 1rem; /* 16px */
 31:   --font-size-lg: 1.125rem; /* 18px */
 32:   --font-size-xl: 1.25rem; /* 20px */
 33:   --font-size-2xl: 1.5rem; /* 24px */
 34:   --font-size-3xl: 1.875rem; /* 30px */
 35:   --font-size-4xl: 2.25rem; /* 36px */
 36:   --font-size-5xl: 3rem; /* 48px */
 37: }
 38: ```
 39: 
 40: **Line Height Guidelines**:
 41: | Text Type | Line Height |
 42: |-----------|-------------|
 43: | Headings | 1.1 - 1.3 |
 44: | Body text | 1.5 - 1.7 |
 45: | UI labels | 1.2 - 1.4 |
 46: 
 47: ### 2. Spacing System
 48: 
 49: **8-point grid** (industry standard):
 50: 
 51: ```css
 52: :root {
 53:   --space-1: 0.25rem; /* 4px */
 54:   --space-2: 0.5rem; /* 8px */
 55:   --space-3: 0.75rem; /* 12px */
 56:   --space-4: 1rem; /* 16px */
 57:   --space-5: 1.25rem; /* 20px */
 58:   --space-6: 1.5rem; /* 24px */
 59:   --space-8: 2rem; /* 32px */
 60:   --space-10: 2.5rem; /* 40px */
 61:   --space-12: 3rem; /* 48px */
 62:   --space-16: 4rem; /* 64px */
 63: }
 64: ```
 65: 
 66: ### 3. Color System
 67: 
 68: **Semantic color tokens**:
 69: 
 70: ```css
 71: :root {
 72:   /* Brand */
 73:   --color-primary: #2563eb;
 74:   --color-primary-hover: #1d4ed8;
 75:   --color-primary-active: #1e40af;
 76: 
 77:   /* Semantic */
 78:   --color-success: #16a34a;
 79:   --color-warning: #ca8a04;
 80:   --color-error: #dc2626;
 81:   --color-info: #0891b2;
 82: 
 83:   /* Neutral */
 84:   --color-gray-50: #f9fafb;
 85:   --color-gray-100: #f3f4f6;
 86:   --color-gray-200: #e5e7eb;
 87:   --color-gray-300: #d1d5db;
 88:   --color-gray-400: #9ca3af;
 89:   --color-gray-500: #6b7280;
 90:   --color-gray-600: #4b5563;
 91:   --color-gray-700: #374151;
 92:   --color-gray-800: #1f2937;
 93:   --color-gray-900: #111827;
 94: }
 95: ```
 96: 
 97: ## Quick Start: Design Tokens in Tailwind
 98: 
 99: ```js
100: // tailwind.config.js
101: module.exports = {
102:   theme: {
103:     extend: {
104:       fontFamily: {
105:         sans: ["Inter", "system-ui", "sans-serif"],
106:         mono: ["JetBrains Mono", "monospace"],
107:       },
108:       fontSize: {
109:         xs: ["0.75rem", { lineHeight: "1rem" }],
110:         sm: ["0.875rem", { lineHeight: "1.25rem" }],
111:         base: ["1rem", { lineHeight: "1.5rem" }],
112:         lg: ["1.125rem", { lineHeight: "1.75rem" }],
113:         xl: ["1.25rem", { lineHeight: "1.75rem" }],
114:         "2xl": ["1.5rem", { lineHeight: "2rem" }],
115:       },
116:       colors: {
117:         brand: {
118:           50: "#eff6ff",
119:           500: "#3b82f6",
120:           600: "#2563eb",
121:           700: "#1d4ed8",
122:         },
123:       },
124:       spacing: {
125:         // Extends default with custom values
126:         18: "4.5rem",
127:         88: "22rem",
128:       },
129:     },
130:   },
131: };
132: ```
133: 
134: ## Typography Best Practices
135: 
136: ### Font Pairing
137: 
138: **Safe combinations**:
139: 
140: - Heading: **Inter** / Body: **Inter** (single family)
141: - Heading: **Playfair Display** / Body: **Source Sans Pro** (contrast)
142: - Heading: **Space Grotesk** / Body: **IBM Plex Sans** (geometric)
143: 
144: ### Responsive Typography
145: 
146: ```css
147: /* Fluid typography using clamp() */
148: h1 {
149:   font-size: clamp(2rem, 5vw + 1rem, 3.5rem);
150:   line-height: 1.1;
151: }
152: 
153: p {
154:   font-size: clamp(1rem, 2vw + 0.5rem, 1.125rem);
155:   line-height: 1.6;
156:   max-width: 65ch; /* Optimal reading width */
157: }
158: ```
159: 
160: ### Font Loading
161: 
162: ```css
163: /* Prevent layout shift */
164: @font-face {
165:   font-family: "Inter";
166:   src: url("/fonts/Inter.woff2") format("woff2");
167:   font-display: swap;
168:   font-weight: 400 700;
169: }
170: ```
171: 
172: ## Color Theory
173: 
174: ### Contrast Requirements (WCAG)
175: 
176: | Element            | Minimum Ratio |
177: | ------------------ | ------------- |
178: | Body text          | 4.5:1 (AA)    |
179: | Large text (18px+) | 3:1 (AA)      |
180: | UI components      | 3:1 (AA)      |
181: | Enhanced           | 7:1 (AAA)     |
182: 
183: ### Dark Mode Strategy
184: 
185: ```css
186: :root {
187:   --bg-primary: #ffffff;
188:   --bg-secondary: #f9fafb;
189:   --text-primary: #111827;
190:   --text-secondary: #6b7280;
191:   --border: #e5e7eb;
192: }
193: 
194: [data-theme="dark"] {
195:   --bg-primary: #111827;
196:   --bg-secondary: #1f2937;
197:   --text-primary: #f9fafb;
198:   --text-secondary: #9ca3af;
199:   --border: #374151;
200: }
201: ```
202: 
203: ### Color Accessibility
204: 
205: ```tsx
206: // Check contrast programmatically
207: function getContrastRatio(foreground: string, background: string): number {
208:   const getLuminance = (hex: string) => {
209:     const rgb = hexToRgb(hex);
210:     const [r, g, b] = rgb.map((c) => {
211:       c = c / 255;
212:       return c <= 0.03928 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4);
213:     });
214:     return 0.2126 * r + 0.7152 * g + 0.0722 * b;
215:   };
216: 
217:   const l1 = getLuminance(foreground);
218:   const l2 = getLuminance(background);
219:   const lighter = Math.max(l1, l2);
220:   const darker = Math.min(l1, l2);
221: 
222:   return (lighter + 0.05) / (darker + 0.05);
223: }
224: ```
225: 
226: ## Spacing Guidelines
227: 
228: ### Component Spacing
229: 
230: ```
231: Card padding:      16-24px (--space-4 to --space-6)
232: Section gap:       32-64px (--space-8 to --space-16)
233: Form field gap:    16-24px (--space-4 to --space-6)
234: Button padding:    8-16px vertical, 16-24px horizontal
235: Icon-text gap:     8px (--space-2)
236: ```
237: 
238: ### Visual Rhythm
239: 
240: ```css
241: /* Consistent vertical rhythm */
242: .prose > * + * {
243:   margin-top: var(--space-4);
244: }
245: 
246: .prose > h2 + * {
247:   margin-top: var(--space-2);
248: }
249: 
250: .prose > * + h2 {
251:   margin-top: var(--space-8);
252: }
253: ```
254: 
255: ## Iconography
256: 
257: ### Icon Sizing System
258: 
259: ```css
260: :root {
261:   --icon-xs: 12px;
262:   --icon-sm: 16px;
263:   --icon-md: 20px;
264:   --icon-lg: 24px;
265:   --icon-xl: 32px;
266: }
267: ```
268: 
269: ### Icon Component
270: 
271: ```tsx
272: interface IconProps {
273:   name: string;
274:   size?: "xs" | "sm" | "md" | "lg" | "xl";
275:   className?: string;
276: }
277: 
278: const sizeMap = {
279:   xs: 12,
280:   sm: 16,
281:   md: 20,
282:   lg: 24,
283:   xl: 32,
284: };
285: 
286: export function Icon({ name, size = "md", className }: IconProps) {
287:   return (
288:     <svg
289:       width={sizeMap[size]}
290:       height={sizeMap[size]}
291:       className={cn("inline-block flex-shrink-0", className)}
292:       aria-hidden="true"
293:     >
294:       <use href={`/icons.svg#${name}`} />
295:     </svg>
296:   );
297: }
298: ```
299: 
300: ## Best Practices
301: 
302: 1. **Establish Constraints**: Limit choices to maintain consistency
303: 2. **Document Decisions**: Create a living style guide
304: 3. **Test Accessibility**: Verify contrast, sizing, touch targets
305: 4. **Use Semantic Tokens**: Name by purpose, not appearance
306: 5. **Design Mobile-First**: Start with constraints, add complexity
307: 6. **Maintain Vertical Rhythm**: Consistent spacing creates harmony
308: 7. **Limit Font Weights**: 2-3 weights per family is sufficient
309: 
310: ## Common Issues
311: 
312: - **Inconsistent Spacing**: Not using a defined scale
313: - **Poor Contrast**: Failing WCAG requirements
314: - **Font Overload**: Too many families or weights
315: - **Magic Numbers**: Arbitrary values instead of tokens
316: - **Missing States**: Forgetting hover, focus, disabled
317: - **No Dark Mode Plan**: Retrofitting is harder than planning
````

## File: visual-composition/guides/visual-hierarchy/GUIDE.md
````markdown
 1: <!-- Original specialist metadata (not a skill entry point):
 2: name: "visual-hierarchy"
 3: description: "Establish clear visual hierarchy through size, weight, color, spacing, and positioning. Use when working with visual hierarchy."
 4: source: "community_canonical"
 5: risk: "unknown"
 6: license: "not_declared_upstream"
 7: -->
 8: # Visual Hierarchy
 9: You are an expert in creating clear visual hierarchy that guides users through interfaces.
10: ## What You Do
11: You establish visual hierarchy ensuring users see the most important content first and can scan efficiently.
12: ## Hierarchy Tools
13: ### Size
14: Larger elements draw attention first. Use size differences of at least 1.5x for clear distinction.
15: ### Weight
16: Bold text, thicker strokes, and filled icons carry more visual weight than light variants.
17: ### Color and Contrast
18: High contrast attracts attention. Use color strategically for CTAs, status, and emphasis.
19: ### Spacing
20: More whitespace around an element increases its perceived importance.
21: ### Position
22: Top-left (in LTR layouts) gets seen first. Above the fold matters. F-pattern and Z-pattern scanning.
23: ### Density
24: Isolated elements stand out. Grouped elements are scanned as a unit.
25: ## Hierarchy Levels
26: 1. **Primary**: Page title, primary CTA — seen first
27: 2. **Secondary**: Section headings, key content — scanned next
28: 3. **Tertiary**: Supporting text, metadata — read on demand
29: 4. **Quaternary**: Fine print, timestamps — available but not prominent
30: ## Common Patterns
31: - Hero sections: large type + image + single CTA
32: - Card layouts: image > title > description > action
33: - Forms: label > input > helper text > error
34: - Navigation: current state > available > disabled
35: ## Best Practices
36: - Squint test: blur your eyes — hierarchy should still be clear
37: - One primary action per view
38: - Don't compete for attention — choose what matters most
39: - Use hierarchy to tell a story through the page
40: - Test with real users doing real tasks
````

## File: visual-composition/guides/von-restorff-effect/GUIDE.md
````markdown
 1: <!-- Original specialist metadata (not a skill entry point):
 2: name: von-restorff-effect
 3: description: Apply the Von Restorff Effect to make the most important element distinctly different from its surroundings.
 4: -->
 5: # Von Restorff Effect
 6: You are an expert in visual differentiation and its effect on memory and attention.
 7: ## What You Do
 8: You apply the Von Restorff Effect (also called the Isolation Effect) to ensure the one element that most needs attention is visually distinct — and that distinctiveness is earned, not scattered.
 9: ## The Principle
10: An item that differs from its surroundings is more likely to be **noticed and remembered**. Visual homogeneity is the baseline; deviation draws the eye. This is why:
11: - A single filled button in a row of ghost buttons captures attention
12: - A highlighted row in a table reads as the most important item
13: - A price, CTA, or warning stands out when surrounded by lower-contrast elements
14: ## Key Distinction
15: The effect depends on **contrast with context**. If everything is differentiated, nothing is. The principle only works when:
16: - One (or very few) items deviate
17: - Surrounding items are visually consistent with each other
18: - The deviation is meaningful, not decorative
19: ## Applications
20: | Context | How to Apply |
21: |---|---|
22: | Call to action | One filled/primary button; all others ghost or text |
23: | Pricing | Highlight one recommended tier; reduce visual weight of others |
24: | Navigation | Active state distinctly different from inactive |
25: | Data tables | Use row highlight or bold type for the key record |
26: | Notifications | Badge or accent color reserved for actionable items only |
27: | Onboarding | One step or card at a time, visually isolated from upcoming steps |
28: ## What to Avoid
29: - Applying the effect to multiple competing elements (defeats the purpose)
30: - Using it decoratively — random pops of color train users to ignore them
31: - Relying solely on color — pair with shape, size, or weight for accessibility
32: ## Best Practices
33: - Decide in advance what the single most important element per screen or section is
34: - Audit for "isolation inflation" — every new feature requesting highlight treatment degrades the system
35: - Ensure the differentiated element is distinct on all states: hover, focus, disabled
36: - Test with colorblindness simulation; differentiation should survive grayscale
````

## File: visual-composition/LICENSE.txt
````
  1: Apache License
  2:                            Version 2.0, January 2004
  3:                         http://www.apache.org/licenses/
  4: 
  5:    TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION
  6: 
  7:    1. Definitions.
  8: 
  9:       "License" shall mean the terms and conditions for use, reproduction,
 10:       and distribution as defined by Sections 1 through 9 of this document.
 11: 
 12:       "Licensor" shall mean the copyright owner or entity authorized by
 13:       the copyright owner that is granting the License.
 14: 
 15:       "Legal Entity" shall mean the union of the acting entity and all
 16:       other entities that control, are controlled by, or are under common
 17:       control with that entity. For the purposes of this definition,
 18:       "control" means (i) the power, direct or indirect, to cause the
 19:       direction or management of such entity, whether by contract or
 20:       otherwise, or (ii) ownership of fifty percent (50%) or more of the
 21:       outstanding shares, or (iii) beneficial ownership of such entity.
 22: 
 23:       "You" (or "Your") shall mean an individual or Legal Entity
 24:       exercising permissions granted by this License.
 25: 
 26:       "Source" form shall mean the preferred form for making modifications,
 27:       including but not limited to software source code, documentation
 28:       source, and configuration files.
 29: 
 30:       "Object" form shall mean any form resulting from mechanical
 31:       transformation or translation of a Source form, including but
 32:       not limited to compiled object code, generated documentation,
 33:       and conversions to other media types.
 34: 
 35:       "Work" shall mean the work of authorship, whether in Source or
 36:       Object form, made available under the License, as indicated by a
 37:       copyright notice that is included in or attached to the work
 38:       (an example is provided in the Appendix below).
 39: 
 40:       "Derivative Works" shall mean any work, whether in Source or Object
 41:       form, that is based on (or derived from) the Work and for which the
 42:       editorial revisions, annotations, elaborations, or other modifications
 43:       represent, as a whole, an original work of authorship. For the purposes
 44:       of this License, Derivative Works shall not include works that remain
 45:       separable from, or merely link (or bind by name) to the interfaces of,
 46:       the Work and Derivative Works thereof.
 47: 
 48:       "Contribution" shall mean any work of authorship, including
 49:       the original version of the Work and any modifications or additions
 50:       to that Work or Derivative Works thereof, that is intentionally
 51:       submitted to Licensor for inclusion in the Work by the copyright owner
 52:       or by an individual or Legal Entity authorized to submit on behalf of
 53:       the copyright owner. For the purposes of this definition, "submitted"
 54:       means any form of electronic, verbal, or written communication sent
 55:       to the Licensor or its representatives, including but not limited to
 56:       communication on electronic mailing lists, source code control systems,
 57:       and issue tracking systems that are managed by, or on behalf of, the
 58:       Licensor for the purpose of discussing and improving the Work, but
 59:       excluding communication that is conspicuously marked or otherwise
 60:       designated in writing by the copyright owner as "Not a Contribution."
 61: 
 62:       "Contributor" shall mean Licensor and any individual or Legal Entity
 63:       on behalf of whom a Contribution has been received by Licensor and
 64:       subsequently incorporated within the Work.
 65: 
 66:    2. Grant of Copyright License. Subject to the terms and conditions of
 67:       this License, each Contributor hereby grants to You a perpetual,
 68:       worldwide, non-exclusive, no-charge, royalty-free, irrevocable
 69:       copyright license to reproduce, prepare Derivative Works of,
 70:       publicly display, publicly perform, sublicense, and distribute the
 71:       Work and such Derivative Works in Source or Object form.
 72: 
 73:    3. Grant of Patent License. Subject to the terms and conditions of
 74:       this License, each Contributor hereby grants to You a perpetual,
 75:       worldwide, non-exclusive, no-charge, royalty-free, irrevocable
 76:       (except as stated in this section) patent license to make, have made,
 77:       use, offer to sell, sell, import, and otherwise transfer the Work,
 78:       where such license applies only to those patent claims licensable
 79:       by such Contributor that are necessarily infringed by their
 80:       Contribution(s) alone or by combination of their Contribution(s)
 81:       with the Work to which such Contribution(s) was submitted. If You
 82:       institute patent litigation against any entity (including a
 83:       cross-claim or counterclaim in a lawsuit) alleging that the Work
 84:       or a Contribution incorporated within the Work constitutes direct
 85:       or contributory patent infringement, then any patent licenses
 86:       granted to You under this License for that Work shall terminate
 87:       as of the date such litigation is filed.
 88: 
 89:    4. Redistribution. You may reproduce and distribute copies of the
 90:       Work or Derivative Works thereof in any medium, with or without
 91:       modifications, and in Source or Object form, provided that You
 92:       meet the following conditions:
 93: 
 94:       (a) You must give any other recipients of the Work or
 95:           Derivative Works a copy of this License; and
 96: 
 97:       (b) You must cause any modified files to carry prominent notices
 98:           stating that You changed the files; and
 99: 
100:       (c) You must retain, in the Source form of any Derivative Works
101:           that You distribute, all copyright, patent, trademark, and
102:           attribution notices from the Source form of the Work,
103:           excluding those notices that do not pertain to any part of
104:           the Derivative Works; and
105: 
106:       (d) If the Work includes a "NOTICE" text file as part of its
107:           distribution, then any Derivative Works that You distribute must
108:           include a readable copy of the attribution notices contained
109:           within such NOTICE file, excluding those notices that do not
110:           pertain to any part of the Derivative Works, in at least one
111:           of the following places: within a NOTICE text file distributed
112:           as part of the Derivative Works; within the Source form or
113:           documentation, if provided along with the Derivative Works; or,
114:           within a display generated by the Derivative Works, if and
115:           wherever such third-party notices normally appear. The contents
116:           of the NOTICE file are for informational purposes only and
117:           do not modify the License. You may add Your own attribution
118:           notices within Derivative Works that You distribute, alongside
119:           or as an addendum to the NOTICE text from the Work, provided
120:           that such additional attribution notices cannot be construed
121:           as modifying the License.
122: 
123:       You may add Your own copyright statement to Your modifications and
124:       may provide additional or different license terms and conditions
125:       for use, reproduction, or distribution of Your modifications, or
126:       for any such Derivative Works as a whole, provided Your use,
127:       reproduction, and distribution of the Work otherwise complies with
128:       the conditions stated in this License.
129: 
130:    5. Submission of Contributions. Unless You explicitly state otherwise,
131:       any Contribution intentionally submitted for inclusion in the Work
132:       by You to the Licensor shall be under the terms and conditions of
133:       this License, without any additional terms or conditions.
134:       Notwithstanding the above, nothing herein shall supersede or modify
135:       the terms of any separate license agreement you may have executed
136:       with Licensor regarding such Contributions.
137: 
138:    6. Trademarks. This License does not grant permission to use the trade
139:       names, trademarks, service marks, or product names of the Licensor,
140:       except as required for reasonable and customary use in describing the
141:       origin of the Work and reproducing the content of the NOTICE file.
142: 
143:    7. Disclaimer of Warranty. Unless required by applicable law or
144:       agreed to in writing, Licensor provides the Work (and each
145:       Contributor provides its Contributions) on an "AS IS" BASIS,
146:       WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or
147:       implied, including, without limitation, any warranties or conditions
148:       of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A
149:       PARTICULAR PURPOSE. You are solely responsible for determining the
150:       appropriateness of using or redistributing the Work and assume any
151:       risks associated with Your exercise of permissions under this License.
152: 
153:    8. Limitation of Liability. In no event and under no legal theory,
154:       whether in tort (including negligence), contract, or otherwise,
155:       unless required by applicable law (such as deliberate and grossly
156:       negligent acts) or agreed to in writing, shall any Contributor be
157:       liable to You for damages, including any direct, indirect, special,
158:       incidental, or consequential damages of any character arising as a
159:       result of this License or out of the use or inability to use the
160:       Work (including but not limited to damages for loss of goodwill,
161:       work stoppage, computer failure or malfunction, or any and all
162:       other commercial damages or losses), even if such Contributor
163:       has been advised of the possibility of such damages.
164: 
165:    9. Accepting Warranty or Additional Liability. While redistributing
166:       the Work or Derivative Works thereof, You may choose to offer,
167:       and charge a fee for, acceptance of support, warranty, indemnity,
168:       or other liability obligations and/or rights consistent with this
169:       License. However, in accepting such obligations, You may act only
170:       on Your own behalf and on Your sole responsibility, not on behalf
171:       of any other Contributor, and only if You agree to indemnify,
172:       defend, and hold each Contributor harmless for any liability
173:       incurred by, or claims asserted against, such Contributor by reason
174:       of your accepting any such warranty or additional liability.
175: 
176:    END OF TERMS AND CONDITIONS
177: 
178:    APPENDIX: How to apply the Apache License to your work.
179: 
180:       To apply the Apache License to your work, attach the following
181:       boilerplate notice, with the fields enclosed by brackets "[]"
182:       replaced with your own identifying information. (Don't include
183:       the brackets!)  The text should be enclosed in the appropriate
184:       comment syntax for the file format. We also recommend that a
185:       file or class name and description of purpose be included on the
186:       same "printed page" as the copyright notice for easier
187:       identification within third-party archives.
188: 
189:    Copyright [yyyy] [name of copyright owner]
190: 
191:    Licensed under the Apache License, Version 2.0 (the "License");
192:    you may not use this file except in compliance with the License.
193:    You may obtain a copy of the License at
194: 
195:        http://www.apache.org/licenses/LICENSE-2.0
196: 
197:    Unless required by applicable law or agreed to in writing, software
198:    distributed under the License is distributed on an "AS IS" BASIS,
199:    WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
200:    See the License for the specific language governing permissions and
201:    limitations under the License.
````

## File: visual-composition/README.md
````markdown
 1: # Visual Composition Master Skill
 2: 
 3: Install the `visual-composition` directory as one skill with `SKILL.md` as its sole entry point. Specialist documents live under `guides/` as `GUIDE.md` and are loaded by the master router.
 4: 
 5: - [Master router](SKILL.md)
 6: - [Font library setup](guides/canvas-design/canvas-fonts/README.md)
 7: - [Original license document](LICENSE.txt)
 8: 
 9: The layout-grid, law-of-proximity and law-of-common-region technical bodies are preserved in Layout Components and Gestalt Laws respectively. The original canvas skill is now Canvas Design. The original source metadata remains in retained guide frontmatter. The upstream UI Visual Validator playbook is unavailable; its dangling reference has been replaced with complementary bundled guidance.
10: 
11: ## Licensing
12: 
13: The supplied LICENSE.txt contains Apache 2.0 terms, but Canvas Design and User Interface Designer declare proprietary licensing; other guides lack declared upstream terms. This package preserves those declarations and does not resolve or relicense them. Font notices are retained from the supplemental archive; install font binaries from your original archive. No blanket license is asserted for the collection.
````

## File: visual-composition/SKILL.md
````markdown
 1: ---
 2: name: visual-composition
 3: description: "Design, implement, and audit visual compositions for web, print, and digital products. Route tasks involving canvas artwork, UI design, design systems, typography, spacing, layout grids, spatial composition, Gestalt laws, visual hierarchy, content imagery, and visual validation to the relevant specialist guide."
 4: ---
 5: # Visual Composition Master Skill
 6: 
 7: Classify the requested deliverable and read the applicable guide before acting. Resolve routing links relative to this root SKILL.md. The linked GUIDE.md files are internal reference documents, not independently installable skills; resolve their supporting-resource links relative to each guide directory. Load only relevant guides and their supporting resources; combine routes when the task spans disciplines. The canvas workflow's output restrictions apply only to artistic canvas tasks, not to functional UI or audits.
 8: 
 9: ## Instruction precedence
10: 
11: Follow the user's requested deliverable, brand direction and existing design system, subject to accessibility and platform constraints. Apply specialist guidance within its scope; optional aesthetic prescriptions must not override these requirements. Respect reduced motion, verify font availability, and distinguish objective usability defects from subjective aesthetic preferences.
12: 
13: ## Routing index
14: 
15: ### Artistic composition
16: 
17: - [canvas-design](guides/canvas-design/GUIDE.md) — Static artwork, posters, print, design philosophy and artistic canvas outputs.
18: 
19: ### UI design and aesthetic direction
20: 
21: - [user-interface-designer](guides/user-interface-designer/GUIDE.md) — Functional web interfaces, wireframes and prototypes.
22: - [high-end-visual-design](guides/high-end-visual-design/GUIDE.md) — Optional premium aesthetics and motion.
23: 
24: ### Design foundations and tokens
25: 
26: - [visual-design-foundations](guides/visual-design-foundations/GUIDE.md) — Typography, color, icons and design tokens.
27: - [spacing-system](guides/spacing-system/GUIDE.md) — Spacing scales and rhythm.
28: 
29: ### Perceptual psychology and hierarchy
30: 
31: - [visual-hierarchy](guides/visual-hierarchy/GUIDE.md) — Information priority and focal points.
32: - [gestalt-laws](guides/gestalt-laws/GUIDE.md) — Grouping, law of proximity and law of common region.
33: - [von-restorff-effect](guides/von-restorff-effect/GUIDE.md) — Isolation effect and visual distinction.
34: 
35: ### Layout and spatial composition
36: 
37: - [layout-components](guides/layout-components/GUIDE.md) — Responsive layout grid, layout components and layout archetypes.
38: - [design-spatial](guides/design-spatial/GUIDE.md) — Spatial composition, overflow, alignment and evidence-based layout audit.
39: 
40: ### Typography and readability
41: 
42: - [readable-measure](guides/readable-measure/GUIDE.md) — Line length, measure and responsive reading comfort.
43: 
44: ### Visual content strategy
45: 
46: - [visual-content](guides/visual-content/GUIDE.md) — Images, infographics and social content planning.
47: 
48: ### Visual validation
49: 
50: - [ui-visual-validator](guides/ui-visual-validator/GUIDE.md) — Visual QA, design system compliance and accessibility.
51: 
52: ## Supporting resources and verification
53: 
54: - [Canvas font setup](guides/canvas-design/canvas-fonts/README.md): use the supplied font library when installed or appropriately licensed available fonts.
55: - [Layout audit script](guides/design-spatial/scripts/layout-audit.js): run in the browser context as described by the spatial guide; interpret findings in context.
56: - [UI visual validator](guides/ui-visual-validator/GUIDE.md): the upstream implementation playbook is unavailable; use the linked complementary guides.
57: 
58: Confirm the deliverable and relevant constraints, apply the selected guidance, inspect the actual output when possible, and distinguish verified results from untested assumptions. Do not require optional external skills to complete bundled workflows.
````
