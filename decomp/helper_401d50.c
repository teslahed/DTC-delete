
void FUN_00401d50(char param_1,undefined4 param_2,undefined4 param_3,
                 CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_> *param_4)

{
  undefined4 uVar1;
  CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_> local_10 [4];
  CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_> local_c [4];
  undefined4 local_8;
  
  if (param_1 == '\0') {
    uVar1 = ATL::operator+(local_c,param_4);
    FUN_004149e0(uVar1);
    FUN_00401320();
  }
  else if (param_1 == '\x01') {
    uVar1 = ATL::operator+(local_10,param_4);
    FUN_004149e0(uVar1);
    FUN_00401320();
  }
  uVar1 = FUN_004015c0();
  FUN_005fe755(uVar1);
  local_8 = FUN_004327a0();
  FUN_004148b0(local_8,0);
  FUN_00401320();
  FUN_00401320();
  return;
}

