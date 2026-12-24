# My AI Engineering Path
<!-- Managed by the ai-engineering-from-scratch learning skills.
     Repo: https://github.com/rohitg00/ai-engineering-from-scratch -->

## Mission
Career change into AI engineering. By the end, build "something that can benefit positively to humanity and my pocket".

## Placement
- Date: 2026-12-16
- Score: 5/10 (Math & Statistics 2/2, Classical ML 1/2, Deep Learning 0/2, NLP & Transformers 0/2, Applied AI 2/2)
- Entry point: Phase 0: Setup & Tooling (self-selected after placement; quiz suggested Phase 3)
- Pace: as fast as possible

## Path
| Phase | Name | Status | Est. hours |
|-------|------|--------|------------|
| 0 | Setup & Tooling | Done | 16 |
| 1 | Math Foundations | Do | 23 |
| 2 | ML Fundamentals | Do | 26 |
| 3 | Deep Learning Core | Do | 15 |
| 4 | Computer Vision | Do | 27 |
| 5 | NLP — Foundations to Advanced | Do | 30 |
| 6 | Speech & Audio | Do | 18 |
| 7 | Transformers Deep Dive | Do | 14 |
| 8 | Generative AI | Do | 14 |
| 9 | Reinforcement Learning | Do | 13 |
| 10 | LLMs from Scratch | Do | 26 |
| 11 | LLM Engineering | Do | 19 |
| 12 | Multimodal AI | Do | 65 |
| 13 | Tools & Protocols | Do | 76 |
| 14 | Agent Engineering | Do | 55 |
| 15 | Autonomous Systems | Do | 20 |
| 16 | Multi-Agent & Swarms | Do | 28 |
| 17 | Infrastructure & Production | Do | 34 |
| 18 | Ethics, Safety & Alignment | Do | 31 |
| 19 | Capstone Projects | Do | 620 |
| | **Total (Review + Do)** | | **1170** |

## Progress log
| Date | Lesson | Quiz | Note |
|------|--------|------|------|
| 2026-12-17 | 00-setup-and-tooling/01-dev-environment | 3/3 | Created .venv (Python 3.12) + numpy/matplotlib/jupyter; verify.py beginner 2/2. Explained venv isolation unprompted. GPU is Quadro M1000M 4GB (old) — plan CPU + Colab. Tip: `!` commands must have no leading space. |
| 2026-12-18 | 00-setup-and-tooling/02-git-and-collaboration | 3/3 | Practiced in ~/git-practice: add/commit/branch/merge (fast-forward)/.gitignore. Predicted wrongly that main would keep the branch's change after checkout — now understands branches swap working files. Unsure at first why staging exists. Still slips on `!` (double `!!`, leading space). Exercise 1 (fork + push my-progress) not done yet: course clone points at upstream. |
| 2026-12-18 | 00-setup-and-tooling/03-gpu-setup-and-cloud | 3/3 | nvidia-smi sees Quadro M1000M in WSL (driver 573.71, CUDA 12.8). Installed torch 2.16.0+cpu via `uv pip` (Maxwell too old for current CUDA wheels). Laptop CPU 5000² matmul 1.3s; Colab T4 0.072s (42x vs Colab CPU 3.0s). Mixed up GB→bytes (said 4GB/2 = 2 million, not 2 billion). Predicted CUDA "True" just because torch installed — now gets the 3-layer stack. Was confused that one Colab cell ran both CPU and GPU — key takeaway: data location (.to("cuda")) decides where math runs. Worried about writing code; reassured it comes in Phase 1-3. |
| 2026-12-18 | 00-setup-and-tooling/04-apis-and-keys | 2/3 | Got why hardcoded keys are dangerous unprompted. Env vars were new — needed them taught before predicting (asked "you haven't taught me"; teach first, then predict). Saw KeyError for a missing env var and a real 401 from Anthropic with a fake key; learned to read tracebacks bottom-up. Confused at first whether the key goes in .env or .gitignore. Missed: picked anthropic-version instead of x-api-key. No real API key yet (deferred to Phase 11). Long `!` commands wrap on paste and break — keep commands short. |
| 2026-12-18 | 00-setup-and-tooling/05-jupyter-notebooks | 3/3 | Warm-up: got x-api-key right (review item cleared). Ran JupyterLab locally from WSL (open the localhost URL in Windows Chrome). Reproduced the out-of-order trap (page x=5, kernel x=10) and fixed with Restart & Run All — predicted both correctly. %timeit: Python list 7.41 ms vs numpy 0.8 ms (~9x); needed help reading ms vs µs and the ± output. Asked "is it for debugging?" — now frames notebooks as "pick which cell to run instead of commenting code out". Left Untitled.ipynb in repo root — move to my-work later. |
| 2026-12-21 | 00-setup-and-tooling/06-python-environments | 3/3 | Chose normal pace over fast mode ("I'm new to all these"). Proved isolation: course .venv numpy 2.5.5 vs ~/env-test numpy 1.26.4 (then deleted env-test). Saw `which python3` change from /usr/bin to .venv after activate. Unsure which file guarantees exact versions (pyproject vs lockfile) — explained with recipe analogy; worth a warm-up question. Conda taught briefly before the quiz (not hands-on). |
| 2026-12-22 | 00-setup-and-tooling/07-docker-for-ai | 3/3 | Split over 2 days. Installed Docker Engine 29.10.2 in WSL (not Desktop); added to docker group; hello-world ok. Ran python:3.10-slim (3.10.22) vs system 3.14.4 vs .venv 3.12. Volume demo: ~/docker-test/note.txt survived `--rm`. Correctly predicted container deletion loses data inside it. Dockerfile / NVIDIA toolkit / Compose taught conceptually only; skipped the 10GB+ CUDA image build (Maxwell GPU). Note: Claude's `!` shell lacks docker group until Claude restarts — run docker in own terminal. |
| 2026-12-22 | 00-setup-and-tooling/08-editor-setup | 2/3 | Uses VS Code connected to WSL. Installed Python (pulled Pylance + debugpy as dependencies), Jupyter, Black, Ruff on the WSL side. Wrote WSL remote settings (formatOnSave, autoSave, basic type checking, ruler 88, notebook output scrolling, Black as Python formatter). Picked .venv as interpreter. Demo: copying from the terminal added 2 leading spaces → IndentationError, so Black refused to format; fixed with Shift+Tab and Black reformatted on save. Saw red (len(5) error) vs yellow (unused import) squiggles. Couldn't say why a red squiggle beats a crash at runtime until given the 2-hour training story. Missed: notebook.output.scrolling purpose. Test file deleted. |
| 2026-12-22 | 00-setup-and-tooling/09-data-management | 3/3 | Warm-up: got notebook.output.scrolling right (review cleared). Installed `datasets` 5.2.0 into .venv. Loaded rotten_tomatoes (8530/1066/1066, 80/10/10) and grasped train vs test through the leaked-exam analogy (overfitting). Seed demo: seed=42 gave the same review twice; predicted seed=7 would differ, and it did. Predicted Parquet smallest / JSON biggest correctly (41K / 60K CSV / 68K). Skipped the math-% and cache predictions; long `-c` commands still wrap, so use small script files. Streaming, LFS and DVC taught conceptually. |
| 2026-12-22 | 00-setup-and-tooling/10-terminal-and-shell | 2/3 | BLITZ mode (learner asked to speed through the rest of Phase 0). Mapped the symbols already used (`\|`, `>`, `>>`, `&&`) and 2>&1. Hands-on: grep loss on a fake log, then wc -l gave 3. tmux, nohup, htop, ssh/scp and -L taught conceptually, not hands-on. Skipped the warm-up answers. Missed: picked "tmux restarts crashed jobs" instead of "detach/reattach and watch live". |
| 2026-12-22 | 00-setup-and-tooling/11-linux-for-ai | 3/3 | BLITZ. Mostly recap of WSL commands used all week. Hands-on: ~/hi.sh gave "Permission denied", ls -l showed no x, `chmod +x` made it run (linked back to the Lesson 04 paste error). du/sort/head, kill, and the macOS `sed -i ''` gotcha taught briefly before the quiz. Didn't answer the tmux warm-up, so that review item stays. |
| 2026-12-22 | 00-setup-and-tooling/12-debugging-and-profiling | 3/3 | BLITZ. Silent-NaN demo: predicted log(0) would crash, but numpy only warned and printed nan, which drove home "AI bugs are silent". Linked data leakage to the leaked-exam analogy. pdb, logging, cProfile, tracemalloc and the GPU OOM steps were mentioned, not practiced. No PyTorch training loop yet; revisit breakpoint() and detect_nan in Phase 3. |
| 2026-12-22 | 00-setup-and-tooling/13-python-for-ai-engineering | 2/2 | Normal pace. Built my-work/phase-00/python_basics.py and ran it with the VS Code ▷ button. Fixed 3 aliasing bugs: alias, the [[0]*3]*2 grid, and the mutable default. Thought the grid line printed "wrong", so it took the sticky-note analogy to see that * 2 shares one row. Couldn't trace the generator slices (batches 3,3,1), so the answer was shown instead. Thought wrong type hints stop Python running. Predicted ~11x for list vs numpy and measured 0.136s vs 0.0114s (~12x). Standardization taught briefly before the quiz. Ideas 7–9 and Build It were covered lightly. |
| 2026-12-24 | 01-math-foundations/01-linear-algebra-intuition | 2/3 | Normal pace, with the lesson screen. Warm-up 2/2 (batches 4,4,2 and mutable default). Wrote dot, magnitude and cosine in my-work/phase-01/vectors.py; wrote the cosine line alone from the formula. Movie [action, romance] example worked well. Got lost when matvec + NumPy came in one message; recovered with three plain dot() calls, then a loop, then `M @ u`. Asked good questions (is a vector a 1x1 matrix? can vectors be written as columns?). Predicted the 3-vs-2 shape error. Projection needed a simpler "up becomes 0" explanation, then recognised [[1,0],[0,0]] as a projection unprompted. Missed: said [1,0,0],[0,1,0],[2,1,0] are independent because no pair are multiples. LoRA was between A and D before picking D after a nudge. Gram-Schmidt and rotation light; PyTorch, Julia and exercises not done. |
| 2026-12-24 | 01-math-foundations/02-vectors-matrices-operations | 2/2 | Normal pace, no lesson screen. Warm-up 2/2: explained v3 = 3v1 + 2v2 unprompted (independence review cleared). Did all the hand math right first time: matrix x matrix, shapes, element-wise, transpose, determinant, broadcasting, and a relu(Wx+b) layer. Turning math into code is the hard part: couldn't fill the `number = dot(row, inputs) + bias` gap, so it was given and traced. Asked about scope (x in dot vs layer), row/bias, append and max(0, n). Wrote `+ b` instead of `+ bias` (told the fix). Wasn't sure how to call and print a function. Scratch layer and NumPy both gave [5, 0]. Classes, 3x3 determinant, Julia and exercises not done. |

## Review queue
- 00-setup-and-tooling/10-terminal-and-shell: tmux vs nohup. tmux lets you detach, reattach and watch live; it does NOT restart crashed jobs.
