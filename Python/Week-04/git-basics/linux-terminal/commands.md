# Week 4 - Linux Terminal Commands Practiced

1. `pwd` — Printed the current working directory.
2. `cd Python/Week-03/expense-tracker` — Navigated into the Week 3 Expense Tracker folder.
3. `ls -la` — Listed all files (including hidden files) with permissions and sizes.
4. `cat README.md` — Displayed the contents of README.md in the terminal.
5. `find . -name "*.py" -type f` — Recursively found all Python files in the project.
6. `grep -in "error" <log-file>.log` — Searched the Expense Tracker log file for error lines (case-insensitive with line numbers).
7. `echo $PATH` — Viewed the directories the shell searches for executable commands.
8. `export STUDY_WEEK=4` — Set an environment variable and verified it with `echo $STUDY_WEEK`.
9. `ps` — Listed running processes and their Process IDs (PIDs).
10. `sleep 60 &` and `kill <PID>` — Started a background process and terminated it using its PID.