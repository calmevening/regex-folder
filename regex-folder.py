#11:45 PM October 17, 2025
#12:16 AM October 18, 2025
#usage: python regex-folder.py C:\\path\\to\\folder\\ regex-string-here
#folder path can use quotation marks ""
import os
import sys
import re

dir = sys.argv[1]
regstr = f'{sys.argv[2]}'

if os.path.isdir(dir): #directory valid
    for root, dirs, i in os.walk(dir): #os.walk actually returns three things so we apparently need three vars
        for list in i: #in the file list,
            with open (os.path.join(dir, list), encoding="utf8") as matchfile:#open file
                for match in re.finditer(regstr, matchfile.read()): #match regex
                    with open("output.txt", "a", encoding="utf8") as myfile:
                        myfile.write(match.group(0) + '\n') #print to txt
                    matchfile.close()
else:
    print("Folder path not valid.")
#repeat

