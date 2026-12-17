from pathlib import Path
from hashlib import sha256
import tarfile, xml.etree.ElementTree as ET
disk=Path("GDN-disk001.vmdk")
ovf=Path("GDN.ovf")
mf=Path("GDN.mf")
ova=Path("../GDN-Virtual-Preview.ova")
def digest(p):return sha256(p.read_bytes()).hexdigest()
def item(**kwargs):
 return "      <Item>\n" + "".join("        <rasd:%s>%s</rasd:%s>\n"%(k,v,k) for k,v in sorted(kwargs.items()))+"      </Item>"
items=[
 item(ElementName="2 virtual CPUs",InstanceID=1,ResourceType=3,VirtualQuantity=2),
 item(AllocationUnits="MegaBytes",ElementName="1024 MB of memory",InstanceID=2,ResourceType=4,VirtualQuantity=1024),
 item(Address=0,ElementName="IDE Controller",InstanceID=3,ResourceSubType="PIIX4",ResourceType=5),
 item(AddressOnParent=0,ElementName="GDN boot disk",HostResource="/disk/vmdisk1",InstanceID=4,Parent=3,ResourceType=17)]
body="\n".join(items)
ovf.write_text(f'''<?xml version="1.0" encoding="UTF-8"?>
<Envelope xmlns="http://schemas.dmtf.org/ovf/envelope/1"
 xmlns:ovf="http://schemas.dmtf.org/ovf/envelope/1"
 xmlns:rasd="http://schemas.dmtf.org/wbem/wscim/1/cim-schema/2/CIM_ResourceAllocationSettingData"
 xmlns:vssd="http://schemas.dmtf.org/wbem/wscim/1/cim-schema/2/CIM_VirtualSystemSettingData"
 xmlns:vbox="http://www.virtualbox.org/ovf/machine">
  <References>
    <File ovf:href="{disk.name}" ovf:id="file1" ovf:size="{disk.stat().st_size}"/>
  </References>
  <DiskSection>
    <Info>Offline demonstration boot disk</Info>
    <Disk ovf:capacity="{Path('vm.raw').stat().st_size}" ovf:diskId="vmdisk1" ovf:fileRef="file1" ovf:format="http://www.vmware.com/interfaces/specifications/vmdk.html#streamOptimized"/>
  </DiskSection>
  <VirtualSystem ovf:id="GDN-Virtual-Preview">
    <Info>OC Labs GDN offline demonstration</Info>
    <Name>GDN Virtual Preview</Name>
    <OperatingSystemSection ovf:id="96">
      <Info>64-bit Linux</Info>
      <Description>Debian Linux (64-bit)</Description>
      <vbox:OSType ovf:required="false">Debian_64</vbox:OSType>
    </OperatingSystemSection>
    <VirtualHardwareSection>
      <Info>Legacy BIOS, 2 CPUs, 1 GiB RAM, IDE disk and no network adapter</Info>
      <System>
        <vssd:ElementName>Virtual Hardware Family</vssd:ElementName>
        <vssd:InstanceID>0</vssd:InstanceID>
        <vssd:VirtualSystemIdentifier>GDN Virtual Preview</vssd:VirtualSystemIdentifier>
        <vssd:VirtualSystemType>virtualbox-2.2</vssd:VirtualSystemType>
      </System>
{body}
    </VirtualHardwareSection>
    <AnnotationSection ovf:required="false">
      <Info>Getting started</Info>
      <Annotation>OC Labs Linux preview. Start the VM and press Enter for the offline RC12 demo. Use left or right for RC11. Keep networking and shared folders off. Press Q twice to power off and clear results.</Annotation>
    </AnnotationSection>
  </VirtualSystem>
</Envelope>
''',encoding="utf-8")
mf.write_text("".join(f"SHA256({p.name})= {digest(p)}\n" for p in (ovf,disk)),encoding="ascii")
with tarfile.open(ova,'w',format=tarfile.USTAR_FORMAT) as t:
 for p in (ovf,mf,disk):
  a=tarfile.TarInfo(p.name);a.size=p.stat().st_size;a.mode=0o644
  with p.open('rb') as f:t.addfile(a,f)
test=Path("testova")
test.mkdir(exist_ok=True)
with tarfile.open(ova) as t:
 assert t.getnames()==[ovf.name,mf.name,disk.name]
 for p in (ovf,mf,disk):
  out=test/p.name
  out.write_bytes(t.extractfile(p.name).read())
  assert digest(p)==digest(out)
root=ET.parse(test/ovf.name).getroot()
assert [i.text for i in root.findall('.//{*}ResourceType')]==['3','4','5','17']
assert root.find('.//{*}File').get('{http://schemas.dmtf.org/ovf/envelope/1}href')==disk.name
assert root.find('.//{*}HostResource').text=='/disk/vmdisk1'
print(ova,digest(ova))
