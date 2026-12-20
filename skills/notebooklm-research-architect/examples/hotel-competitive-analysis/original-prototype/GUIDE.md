# NotebookLM Master Research Skill

Welcome to the NotebookLM Master Research Skill. This framework is designed to force NotebookLM to generate comprehensive, precisely formatted, and un-hallucinated reports using the "Create report" functionality.

## Folder Structure
* **01_Setup_System_Documents**: Contains the baseline rulebook and formatting example. Upload these first and tag them with `[System_Instructions]`.
* **02_Data_Acquisition**: Contains the initial web search prompt to gather data. Run this in the main chat.
* **03_Report_Generation**: Contains the specific, chunked prompts to use in the "Create report" modal.

## How to Use
1. Unzip this package.
2. Open your NotebookLM workspace.
3. Upload the files from `01_Setup_System_Documents`. Create a tag named `[System_Instructions]` and apply it to both files.
4. Copy the text from `02_Data_Acquisition/01_Source_Gathering_Prompt.txt` and paste it into the NotebookLM chat (or Discover Sources) to gather your competitor data.
5. Once sources are gathered, use the **Create report** -> **Document** -> **Create Your Own** feature. 
6. Copy and paste the prompts from `03_Report_Generation` one by one to generate your modular report sections.
