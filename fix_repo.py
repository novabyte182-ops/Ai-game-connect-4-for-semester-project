"""Fix the Connect Four repository: clean stray files, add the final project, commit by feature.

Usage:
    python fix_repo.py "<path to your cloned repository>" "<path to the unzipped FINAL-clean folder>"

It never pushes. After it finishes, press "Push origin" in GitHub Desktop (or run: git push).
All commits are made with YOUR git identity.
"""
import os
import shutil
import subprocess
import sys

STRAY = [
    "connect-four-ai-step11", "connect-four-ai-step13", "connect-four-ai-steps5-10",
    "step 1", "__init__.py", "evaluation.py", "game.py", "greedy_player.py", "match.py",
    "minimax_player.py", "random_player.py", "test_game.py", "test_minimax.py", "test_players.py",
]

GROUPS = [
    ("Add game rules with win and draw detection",
     ["connect4/agent.py", "connect4/game.py", "tests/test_game.py"]),
    ("Add random and greedy baseline players",
     ["connect4/players/__init__.py", "connect4/players/random_player.py", "connect4/players/greedy_player.py",
      "connect4/match.py", "tests/test_players.py"]),
    ("Add minimax, alpha-beta search and heuristic evaluation",
     ["connect4/search_common.py", "connect4/evaluation.py", "connect4/players/minimax_player.py",
      "connect4/players/alphabeta_player.py", "tests/test_minimax.py", "tests/test_alphabeta.py"]),
    ("Add expectimax, noisy opponent and difficulty levels",
     ["connect4/players/expectimax_player.py", "connect4/players/noisy_player.py",
      "connect4/players/factory.py", "tests/test_expectimax.py"]),
    ("Add tournament runner, experiments and results",
     ["connect4/tournament.py", "connect4/experiments.py", "tests/test_tournament.py", "results", "requirements.txt"]),
    ("Add Pygame screen and game session",
     ["connect4/session.py", "connect4/ui.py", "tests/test_session.py", "tests/test_ui.py"]),
    ("Add edge-case tests", ["tests/test_edge_cases.py"]),
    ("Add terminal demo and sample outputs",
     ["connect4/render.py", "connect4/demo.py", "tests/test_demo.py", "examples"]),
    ("Add architecture diagram and project documents",
     ["README.md", "DECISIONS.md", "FLOW.md", "AGENTS.md", "docs", ".env.example", ".gitignore"]),
    ("Add contribution, reflection and AI usage notes",
     ["CONTRIBUTING.md", "REFLECTION.md", "AI_USAGE.md"]),
]


def git(repo, *args, check=True):
    result = subprocess.run(["git", *args], cwd=repo, capture_output=True, text=True)
    if check and result.returncode != 0:
        sys.exit(f"git {' '.join(args)} failed:\n{result.stdout}{result.stderr}")
    return result


def commit(repo, message, paths):
    git(repo, "add", "--", *paths)
    if git(repo, "diff", "--cached", "--quiet", check=False).returncode == 0:
        print(f"  (nothing to commit, skipped) {message}")
        return
    git(repo, "commit", "-m", message)
    print(f"  committed: {message}")


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    repo, clean = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
    if not os.path.isdir(os.path.join(repo, ".git")):
        sys.exit(f"{repo} is not a git repository (no .git folder). Clone your repository first.")
    if not os.path.isfile(os.path.join(clean, "connect4", "agent.py")):
        sys.exit(f"{clean} does not look like the unzipped FINAL-clean folder (connect4/agent.py not found).\n"
                 "Point to the folder that directly contains connect4, tests and README.md.")
    if not git(repo, "config", "user.name", check=False).stdout.strip() or not git(repo, "config", "user.email", check=False).stdout.strip():
        sys.exit("Git does not know who you are yet. Run these two lines once, with your details, then try again:\n"
                 '  git config --global user.name "Your Name"\n  git config --global user.email "you@example.com"')
    if git(repo, "status", "--porcelain").stdout.strip():
        sys.exit("Your repository has uncommitted changes. Commit or discard them first, then run this again.")

    print("1. Removing misplaced folders and stray files")
    present = [p for p in STRAY if os.path.exists(os.path.join(repo, p))]
    if present:
        git(repo, "rm", "-r", "-q", "--", *present)
        git(repo, "commit", "-q", "-m", "Remove misplaced upload folders and stray root files")
        print(f"  removed {len(present)} items")
    else:
        print("  nothing to remove")

    print("2. Copying the final project into the repository")
    for name in os.listdir(clean):
        if name in (".git", "__pycache__"):
            continue
        source, target = os.path.join(clean, name), os.path.join(repo, name)
        if os.path.isdir(source):
            shutil.copytree(source, target, dirs_exist_ok=True,
                            ignore=shutil.ignore_patterns("__pycache__", ".pytest_cache"))
        else:
            shutil.copy2(source, target)

    print("3. Committing by feature")
    for message, paths in GROUPS:
        commit(repo, message, paths)

    leftover = git(repo, "status", "--porcelain").stdout.strip()
    if leftover:
        print("\nFiles not committed (check them):\n" + leftover)
    print("\nDone. Last commits:")
    print(git(repo, "log", "--oneline", "-14").stdout)
    print("Next: run  python -m pytest  then press 'Push origin' in GitHub Desktop (or run: git push).")


if __name__ == "__main__":
    main()
