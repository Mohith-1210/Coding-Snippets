#Git branching and Merge notes

-> A branch is a lightweight movable pointer to commit.
-> Fast-forward merge: It happens when the target branch('main' or 'master') has no new commits since the feature  branch split off, so Git just moves the 'main' ponter forward without creating a merge commit.
-> Three-way merge: It happens when both the branches are changed; Git creates a new merge commit with two pointers.
-> After merging, we should delete the feature branch using 'git branch -d <branch-name>'.