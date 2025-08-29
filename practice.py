parkName = "Parks_sd"
print(parkName)
Parks_sd
shapeExt = "Parks_sd.shp"
parkName + shapeExt
'Parks_sdParks_sd.shp'
parkZip = 520
parkName + parkZip + shapeExt
Traceback (most recent call last):
﻿  File "<string>", line 1, in <module>
﻿TypeError: can only concatenate str (not "int") to str
﻿
park = parkName + str(parkZip) + shapeExt
print(park)
Parks_sd520Parks_sd.shp
park[8:11]
'520'
park[-1]
'p'
schoolName + shapeExt
Traceback (most recent call last):
﻿  File "<string>", line 1, in <module>
﻿NameError: name 'schoolName' is not defined
﻿
schoolName = "School_sd454"
school = schoolName + park[-4]
print(school)
School_sd454.
school = schoolName + park[-3]
print(school)
School_sd454s
