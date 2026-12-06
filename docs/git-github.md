# Git and GitHub | Git र GitHub

## नेपाली

Git एउटा version control system हो। यसले फाइलमा भएका परिवर्तनहरूको इतिहास राख्न मद्दत गर्छ।

GitHub Git repository होस्ट गर्न र अरूसँग सहकार्य गर्न प्रयोग हुने सेवा हो। Git र GitHub एउटै कुरा होइनन्।

### १. Git स्थापना र जाँच

```bash
git --version
```

Git उपलब्ध छैन भने [Git को आधिकारिक वेबसाइट](https://git-scm.com/downloads) बाट स्थापना गर्नुहोस्।

### २. आफ्नो commit identity सेट गर्ने

```bash
git config --global user.name "Your Name"
git config --global user.email "your-email@example.com"
```

यी सेटिङहरू आफ्नो Git commit मा लेखकको विवरण राख्न प्रयोग हुन्छन्।

एउटा repository मा मात्र identity सेट गर्न `--global` हटाउन सकिन्छ।

### ३. Repository सुरु गर्ने

```bash
mkdir my-project
cd my-project
git init
```

### ४. परिवर्तन commit गर्ने

```bash
git status
git add README.md
git commit -m "docs: add project introduction"
```

`git add` ले अर्को commit मा राख्ने परिवर्तन छान्छ। `git commit` ले ती परिवर्तनको snapshot बनाउँछ।

### ५. Remote repository जोड्ने

```bash
git remote add origin https://github.com/USERNAME/REPOSITORY.git
git branch -M main
git push -u origin main
```

आफ्नो वास्तविक GitHub username र repository URL प्रयोग गर्नुहोस्।

### ६. दैनिक प्रयोगका command

```bash
git status
git diff
git add .
git commit -m "describe the change"
git pull
git push
git log --oneline
```

`git add .` चलाउनु अघि `git status` हेर्नुहोस्। अनावश्यक file, secret वा generated output commit नगर्नुहोस्।

## English

Git records changes to files over time. A Git repository contains project history, allowing developers to inspect changes and collaborate.

GitHub hosts Git repositories and provides collaboration tools such as pull requests, issues and code review.

### A simple workflow

```bash
git status
git diff
git add .
git commit -m "describe the change"
git push
```

Before pushing, inspect the staged changes:

```bash
git diff --cached
```

### Branches

Branches allow work to be developed separately from the main line of development.

```bash
git switch -c feature/my-change
```

After testing, push the branch:

```bash
git push -u origin feature/my-change
```

### Pull requests

A pull request proposes changes from one branch to another. It allows discussion, review and automated checks before merging.

### Safety

- Never commit passwords, private keys or API tokens.
- Do not force-push to a shared branch unless the team explicitly agrees.
- Review staged changes before committing.
- Use descriptive commit messages.

### Further reading

- [Git documentation](https://git-scm.com/doc)
- [GitHub documentation](https://docs.github.com/en)
