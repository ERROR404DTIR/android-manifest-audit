#!/usr/bin/env python3
"""Static checks for AndroidManifest.xml."""
import argparse,json,sys
from xml.etree import ElementTree as ET
A="{http://schemas.android.com/apk/res/android}"
def audit(path):
 root=ET.parse(path).getroot();issues=[];app=root.find("application");sdk=root.find("uses-sdk")
 permissions=[x.get(A+"name","") for x in root if x.tag.endswith("uses-permission")]
 result={"package":root.get("package"),"permissions":permissions,"min_sdk":sdk.get(A+"minSdkVersion") if sdk is not None else None,"target_sdk":sdk.get(A+"targetSdkVersion") if sdk is not None else None,"components":[],"issues":issues}
 if app is not None:
  if app.get(A+"debuggable","false").lower()=="true":issues.append({"level":"error","code":"debuggable-enabled"})
  if app.get(A+"usesCleartextTraffic","false").lower()=="true":issues.append({"level":"warning","code":"cleartext-traffic-enabled"})
  for tag in ("activity","activity-alias","service","receiver","provider"):
   for node in app.findall(tag):
    item={"type":tag,"name":node.get(A+"name"),"exported":node.get(A+"exported"),"permission":node.get(A+"permission")}
    result["components"].append(item)
    if item["exported"]=="true" and not item["permission"]:issues.append({"level":"warning","code":"exported-without-permission","component":item["name"]})
 return result
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument("manifest");p.add_argument("--json",action="store_true");a=p.parse_args()
 try:r=audit(a.manifest)
 except (OSError,ET.ParseError) as e:print("android-manifest-audit:",e,file=sys.stderr);return 2
 if a.json:print(json.dumps(r,indent=2))
 else:
  print("Package:",r["package"] or "unknown");print("Permissions:",len(r["permissions"]))
  for x in r["issues"]:print(x["level"].upper(),x["code"],x.get("component",""))
 return 1 if any(x["level"]=="error" for x in r["issues"]) else 0
if __name__=="__main__":raise SystemExit(main())
