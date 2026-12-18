
import os
import re
rows = next(os.scandir('/input')).path
open(re.sub('in', 'out', rows), 'w').write(re.sub(r'(.)(\1+|\d+)', lambda argv: argv[2]<'a' and argv[1]*int(argv[2]) or argv[1]+str(len(argv[0])), open(rows).read()[2:]))