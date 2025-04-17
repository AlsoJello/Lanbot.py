# Hello! This is the repository for Lanbot.py, my personal discord bot with some fun features that I've used to practice python.

This bot makes use of pycord, openpyxl, and dotenv. I am not an expert and this bot is entirely made for my own pleasure.

## Lanbot.py Features:
	
> - Profile Commenting and Viewing
> 
> - Slap (An incognito dm, this allows users to send anonymous dms to one another)
>
> - Custom Embeds (An easy way to create embeds for fancier messages)

## Profile Commenting and Viewing:
 
Lanbot.py has it's own custom profile and comment management, as it will use an excel spreadsheet to store comments and the users they go with. I recommend using LibreOffice Calc to open and modify this spreadsheet, but it will work just as well in Microsoft Excel. Lanbot.py does not hold more than three comments at a time, to see past comments you can always refer to the user's dms with the bots. This means only the user has full access to their own comment history.
> - [A1] Contains an index number to tell the bot how many boxes should be checked, this should always be two more than the amount of users.
>   
> - [A2+] Contains the usernames for each user
>   
> - [B2+] Contains the latest comment made on the user's profile
>   
> - [C2+] Contains the second latest comment on the user's profile
>   
> - [D2+] Contains the third latest comment on the user's profile
>   
> - [Column 1] Can be used to hold future data such as total comments posted and such.
## Example Workbook
> ![ExampleWorkbook](exampleWorkbook.png "ExampleWorkbook")
