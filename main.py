import os
os.system(r"cd /input;set *;perl -pe's/..//;s/(.)(\d+|\1+)/$2>0?$1x$2:$1.length$&/ge' *>/output/${1%??}out")