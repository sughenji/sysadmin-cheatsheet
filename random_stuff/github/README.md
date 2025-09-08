```table-of-contents
```


# Authentication with SSH

Create SSH pairs:

```bash
ssh-keygen -t rsa -C github
```

(then we need to upload **public** key to our repository)

start SSH agent and add our private key:

```bash
eval $(ssh-agent)
ssh-add id_rsa_github
```

switch to ssh authentication

```bash
git remote set-url origin git@github.com:sughenji/nomedelrepository.git
```

# working with repositories
## check if local repo is up-to-date with remote

```bash
$ git remote show origin
* remote origin
  Fetch URL: https://github.com/sughenji/Joyce.git
  Push  URL: https://github.com/sughenji/Joyce.git
  HEAD branch: main
  Remote branch:
    main tracked
  Local branch configured for 'git pull':
    main merges with remote main
  Local ref configured for 'git push':
    main pushes to main (up to date) <===========
```

## branch

### create branch

```bash
$ git checkout -b master1
```
### check current branch

```bash
$ git branch
  main
* master1 <====
```

### check the remote branch

```bash
$ git branch -r
  origin/HEAD -> origin/main
  origin/main
  origin/master1
```

### delete branch

```bash
$ git branch -d master1
```

use `-D` to "force" deletion

```bash
$ git branch -d master1
error: the branch 'master1' is not fully merged
hint: If you are sure you want to delete it, run 'git branch -D master1'
hint: Disable this message with "git config advice.forceDeleteBranch false"

sugo@GRAVITY MINGW64 /f/bla (main)
$ git branch -D master1
Deleted branch master1 (was 21425cf).
```


