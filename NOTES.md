# What I checked, and what the agent got wrong

Write this yourself, in your own words. It is the part of the repo that proves the work is yours.

## What the agent got wrong
The agent used Unicode characters in the first edit of the 'analyze.py' script which were soon after changed so that the script could be run.

## What I checked before I accepted its work
I checked through the essential constants in the code to ensure none of their values had changed. I ran the verify.py file along with the two testing files to ensure that the tests worked and the code was returning an acceptable output. I manually checked the basic math calculations by hand to ensure that they were correct.

## What the data actually said
The most obvious guesses for a breakdown were the total mileage and car age, however both have near-zero correlations with breakdown. The data actually states that the biggest reasons for breakdown was the distance driven since the last service, how hard the car is driven and how hard they are loaded.