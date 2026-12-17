import re
p="android/app/src/main/res/values/styles.xml"
s=open(p).read()
extra='''<item name="android:background">@android:color/black</item>
        <item name="android:windowBackground">@android:color/black</item>
        <item name="android:statusBarColor">@android:color/black</item>
        <item name="android:navigationBarColor">@android:color/black</item>
        <item name="android:windowFullscreen">false</item>'''
s=s.replace('<item name="android:background">@null</item>',extra)
open(p,"w").write(s)
m="android/app/src/main/AndroidManifest.xml"
t=open(m).read()
if "screenOrientation" not in t:
    t=t.replace('<activity','<activity android:screenOrientation="portrait"',1)
open(m,"w").write(t)
print("patched")
