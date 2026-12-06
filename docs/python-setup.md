# Python Environment Setup | Python वातावरण तयार गर्ने

## नेपाली

Python परियोजना सुरु गर्दा छुट्टै virtual environment प्रयोग गर्नु राम्रो अभ्यास हो। यसले एउटा परियोजनाका package अर्को परियोजनामा अनावश्यक रूपमा मिसिनबाट जोगाउँछ।

### १. Python जाँच गर्ने

macOS वा Linux:

```bash
python3 --version
```

Windows:

```powershell
py --version
```

Python उपलब्ध छैन भने [Python को आधिकारिक वेबसाइट](https://www.python.org/downloads/) बाट आफ्नो प्रणालीका लागि उपयुक्त संस्करण स्थापना गर्नुहोस्। प्रयोग गर्ने संस्करण परियोजनाको आवश्यकतासँग मिलेको हुनुपर्छ।

### २. परियोजना फोल्डर बनाउने

```bash
mkdir my-project
cd my-project
```

### ३. Virtual environment बनाउने

macOS वा Linux:

```bash
python3 -m venv .venv
```

Windows:

```powershell
py -m venv .venv
```

### ४. वातावरण सक्रिय गर्ने

macOS वा Linux:

```bash
source .venv/bin/activate
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Windows Command Prompt:

```bat
.venv\Scripts\activate.bat
```

सक्रिय भएपछि terminal prompt मा प्रायः `(.venv)` देखिन्छ।

### ५. Package स्थापना गर्ने

```bash
python -m pip install requests
```

Package स्थापना गर्न `python -m pip` प्रयोग गर्दा सक्रिय Python वातावरणकै pip प्रयोग हुन्छ।

### ६. वातावरण बन्द गर्ने

```bash
deactivate
```

Virtual environment सामान्यतया Git मा commit गर्नु हुँदैन। `.venv/` लाई `.gitignore` मा राख्नुहोस्।

## English

A virtual environment isolates project dependencies. It reduces conflicts between projects that require different package versions.

### Basic workflow

1. Check that Python is installed.
2. Create a project directory.
3. Create a virtual environment with `python -m venv .venv`.
4. Activate it using the command for your operating system.
5. Install project dependencies.
6. Run your application and tests.
7. Use `deactivate` when finished.

### Useful commands

```bash
python --version
python -m pip --version
python -m pip list
python -m pip install package-name
python -m pip freeze
```

`pip freeze` prints installed package versions. It can be redirected to a requirements file when a project uses that dependency-management approach:

```bash
python -m pip freeze > requirements.txt
```

Do not blindly install every package listed in an unfamiliar requirements file. Review dependencies and their sources first.

### Further reading

- [Python virtual environments](https://docs.python.org/3/tutorial/venv.html)
- [Python packaging guide](https://packaging.python.org/)
