# Conrad's "Chance" Analysis Repository

This repository contains the data and analysis scripts for an article about testing LLM context handling and understanding using Joseph Conrad's text, specifically Chapter 1 of the novel "Chance". The project compares different models' abilities to analyze literary text through structured prompts and evaluations.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Directory Structure

```
.
├── data/                    # Source text files organized by parts
│   ├── part1/               # Part I of the novel
│   │   ├── chapter1.txt
│   │   ├── chapter2.txt
│   │   ├── ... (chapters 3-7)
│   │   └── prompt.txt
│   └── part2/               # Part II of the novel
│       ├── chapter1.txt
│       ├── chapter2.txt
│       └── ... (chapters 3-6)
├── chance_proj/             # Analysis outputs from chapter1_analysis.chatdsl
├── chance_proj_questions/   # Analysis outputs from chapter1_questions.chatdsl
├── *.chatdsl                # ChatDSL scripts for running analyses
├── conrad_chance.txt        # Full text of Conrad's "Chance"
├── conrad_split.py          # Script to split the novel into chapter files
└── README.md                # This file
```

## Key Files

### Source Text
- `conrad_chance.txt` - Complete text of Joseph Conrad's "Chance" (Project Gutenberg edition)
- `data/part*/chapter*.txt` - Split chapters organized by parts (created by conrad_split.py)

### Analysis Scripts (ChatDSL)
These scripts define workflows for analyzing the text using different AI models:

1. **chapter1_analysis.chatdsl**
   - Compares Gemma4 and Qwen3 analyses of Chapter 1
   - Uses Mistral as a judge model to compare the analyses
   - Generates detailed comparison reports and scoring tables
   - Outputs saved to `chance_proj/` directory

2. **chapter1_questions.chatdsl**
   - Similar analysis focused on specific questions about Chapter 1
   - Outputs saved to `chance_proj_questions/` directory

3. **chapter1_q2.chatdsl & chapter1_q2_v2.chatdsl**
   - Analysis scripts for Question 2 of Chapter 1 (specific analytical tasks)
   - Compare different model responses to targeted questions

### Processing Scripts
- `conrad_split.py` - Python script that splits `conrad_chance.txt` into individual chapter files organized by part

### Output Directories
- `chance_proj/` - Contains results from chapter1_analysis.chatdsl:
  - Individual model analyses (gemma4_*, qwen3_*)
  - Comparison reports
  - Final scoring tables
- `chance_proj_questions/` - Contains results from chapter1_questions.chatdsl with similar structure

## How It Works

1. The `conrad_split.py` script processes the full novel text into organized chapter files
2. ChatDSL scripts define analysis workflows:
   - Load source text into filebanks
   - Run analyses with different AI models
   - Use judge models to compare and score the analyses
   - Generate structured reports comparing model performance
3. Results are saved in organized directories for easy comparison

## Usage

To reproduce the analyses:
1. Ensure you have the required AI models accessible (Gemma4, Qwen3, Mistral, etc. via llama.cpp or similar)
2. Run the ChatDSL scripts using the chatdsl interpreter (https://github.com/jon2allen/chatybot)
3. Examine the output files in the respective directories to compare model performances

The project demonstrates a framework for comparative literary analysis using multiple AI models with structured evaluation criteria.