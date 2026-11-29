# GitHub e Upload Korar Guide - Bossco-x86_64

## Method 1: Website theke (Sobcheye sohoj, kono command lagbe na)

1. github.com e jao, login koro
2. Uporer dan dike `+` > `New repository` chap dao
3. Repository name dao: `Bossco-x86_64`
4. Public ba Private select koro
5. `Create repository` chap dao
6. Notun page e `uploading an existing file` link e chap dao
7. Ei folder er sob file drag kore dao, ba `choose your files` diye select koro
8. Niche `Commit changes` chap dao

Bas, hoye gelo. Ekhon je keu ei link diye dekhte parbe:
`https://github.com/TOMAR-USERNAME/Bossco-x86_64`

## Method 2: Termux theke git command diye

### Prothombar setup (ekbar i lagbe)

```bash
pkg install git -y
git config --global user.name "Tomar Naam"
git config --global user.email "tomar@email.com"
```

### Token banao (Password diye push hobe na)

1. GitHub e jao > Profile pic > Settings
2. Niche `Developer settings` > `Personal access tokens` > `Tokens (classic)`
3. `Generate new token (classic)` chap dao
4. Note dao: `Bossco`
5. `repo` er pase tick dao
6. `Generate token` chap dao, token ta copy kore rakho
   Token ta ar dekhabe na, tai ekhoni save koro.

### Folder theke push koro

```bash
cd /sdcard/Download
unzip Bossco-x86_64.zip
cd Bossco-x86_64

git init
git add .
git commit -m "Bossco v2.0 - Check Architecture soho, Termux x86_64"
git branch -M main
git remote add origin https://github.com/TOMAR-USERNAME/Bossco-x86_64.git
git push -u origin main
```

Username bolle tomar GitHub username dao, password bolle token ta dao.

### Porer bar kono file change korle

```bash
cd Bossco-x86_64
git add .
git commit -m "Update"
git push
```

## Onno keu kibabe download korbe

```bash
git clone https://github.com/TOMAR-USERNAME/Bossco-x86_64.git
cd Bossco-x86_64
python Bossco.py
```

## Mone rekho

- `.so` file upload korar dorkar nai. Source (.py) upload korlei hobe.
  Je download korbe, se `bash build.sh` diye nijer device er .so banabe.
- `__pycache__` ar `*.so` .gitignore e ache, tai `git add .` korleo egulo jabe na.
