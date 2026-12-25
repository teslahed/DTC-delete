
void __thiscall FUN_00413db0(undefined4 param_1,undefined4 param_2)

{
  int iVar1;
  undefined4 uVar2;
  uint uVar3;
  
  iVar1 = FUN_00413e00(param_2,0xffffffff,param_1);
  uVar3 = (uint)(iVar1 != 0);
  if (uVar3 == 0) {
    FUN_004013b0(0x80004005);
  }
  uVar2 = FUN_004015c0(param_2,param_1,uVar3);
  FUN_004145d0(uVar2);
  return;
}

