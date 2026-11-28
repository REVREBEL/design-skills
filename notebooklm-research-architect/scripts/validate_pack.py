#!/usr/bin/env python3
"""Structural QA for NotebookLM prompt packs; does not validate factual claims."""
import argparse
from pathlib import Path
import re
import sys

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('path',type=Path)
args=parser.parse_args()
text=args.path.read_text(encoding='utf-8')
issues=[]
heads=re.findall(r'(?im)^\s*(?:#{1,4}\s*)?(Prompt\s+(\d+)\s*[—–:-]\s*.+)$',text)
nums=[int(num) for _,num in heads]
if not nums or nums[0]!=1: issues.append('Missing Prompt 1')
if nums and nums!=list(range(1,len(nums)+1)): issues.append(f'Prompts not sequential: {nums}')
if not re.search(r'(?i)SOURCE\s+A\s*[—–:-]\s*.*(standards|guidelines)',text): issues.append('Missing SOURCE A standards block')
if len(re.findall(r'(?m)^---\s*$',text)) < max(4,2*(len(nums)+1)):
 issues.append('Likely missing delimiter lines (expected copy-ready blocks)')
if nums:
 chunks=re.split(r'(?im)^(?:#{1,4}\s*)?Prompt\s+\d+\s*[—–:-]\s*',text)
 prompt1=chunks[1] if len(chunks)>1 else ''
 if not re.search(r'(?i)source',prompt1): issues.append('Prompt 1 lacks source discovery criteria')
 if not re.search(r'(?i)(do not|not to|only|no)\s+.{0,80}(report|conclusion|synthesi|topic)',prompt1): issues.append('Prompt 1 lacks an explicit no-topic-report stop rule')
 for i,chunk in enumerate(chunks[2:],start=2):
  # optional synthesis and audit are not independent research prompts
  is_topic=not re.search(r'(?i)^.{0,85}(synthesis|audit|gap check)',chunk)
  if is_topic and not re.search(r'(?i)(independent|standalone|stand-alone|do not (?:assume|rely))',chunk):
   issues.append(f'Prompt {i} may rely on previous context')
  if is_topic and not re.search(r'(?i)(citation|cite|source)',chunk): issues.append(f'Prompt {i} has no citation/source grounding clause')
for phrase in ['all sources have been added','i have imported every source','the previous report established']:
 if phrase in text.lower():issues.append('Possible unverified import/prior-report assertion: '+phrase)
print(f'File: {args.path}\nPrompts: {nums}\nSOURCE A: {bool(re.search(r"SOURCE\s+A",text))}\nIssues: {len(issues)}')
for issue in issues:print(' - '+issue)
sys.exit(1 if issues else 0)
