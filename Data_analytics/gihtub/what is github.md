# what is github ? 
1. github is an web-based plateform used for version control and collaborate code with one system to another.

2. github is used to manage and store code on its server

3. github provides repository to store code and manage it with version control system.

4. github shares code with other developers and allows them to contribute to the project.

# how to create a account on github ?
1. go to github.com
2. click on sign up button
3. enter your username, email address and password(go with gmail or any other email address)
4. click on create account button
5. verify your email address by clicking on the link sent to your email
6. after verification you can login to your account and start using github.
7. logged in with your account in github
8. create a new repository by clicking on the "New" button on the repositories page.
9. upload your code from local machine to the repository by clicking on the "Upload files" button.
10. after upload data your can download it from the repository by clicking on the "Download" button.

**repository name**: it is the name of the project or code that you want to store in github.

```
https://github.com/Brijesh1990/data_analytics-data_science_01december.git

```


# how to upload data via git commands ?


```
echo "# data_analytics-data_science_01december" >> README.md
git init
git add README.md
git commit -m "first commit"
git branch -M main
git remote add origin https://github.com/Brijesh1990/data_analytics-data_science_01december.git
git push -u origin main

```