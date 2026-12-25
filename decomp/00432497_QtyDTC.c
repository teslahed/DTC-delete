
undefined4 __fastcall FUN_00431fb0(CDialog *param_1)

{
  undefined4 uVar1;
  int iVar2;
  int *unaff_FS_OFFSET;
  __uint64 _Var3;
  undefined1 local_68 [4];
  void *local_64;
  CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_> local_60 [4];
  int local_5c;
  undefined1 local_58 [4];
  undefined1 local_54 [4];
  uint local_50;
  CFile local_44 [16];
  void *local_34;
  void *local_2c;
  int local_28;
  uint local_24;
  uint local_20;
  int local_1c;
  undefined4 local_18;
  int local_14;
  int local_10;
  undefined1 *puStack_c;
  int local_8;
  
  local_8 = 0xffffffff;
  puStack_c = &LAB_0063b207;
  local_10 = *unaff_FS_OFFSET;
  *unaff_FS_OFFSET = (int)&local_10;
  CDialog::OnInitDialog(param_1);
  CStringT<>();
  local_8 = 0;
  CStringT<>();
  local_8._0_1_ = 1;
  CFile::CFile(local_44);
  local_8._0_1_ = 2;
  ATL::operator+(local_60,(char *)(param_1 + 0x88));
  local_8._0_1_ = 3;
  uVar1 = FUN_004015c0();
  local_5c = FUN_00601f46(uVar1);
  local_8 = CONCAT31(local_8._1_3_,2);
  FUN_00401320();
  if (local_5c == 0) {
    FUN_005fa377("Do not found file description.");
  }
  else {
    CFile::SeekToBegin(local_44);
    _Var3 = CFile::GetLength(local_44);
    local_20 = (uint)_Var3;
    local_64 = operator_new(local_20);
    local_2c = local_64;
    FUN_00601898();
    FUN_00601b28();
  }
  local_34 = local_2c;
  CStringT<>();
  local_8._0_1_ = 4;
  CStringT<>();
  local_8._0_1_ = 5;
  CStringT<>();
  local_8 = CONCAT31(local_8._1_3_,6);
  local_50 = FUN_00413630(*(undefined4 *)(param_1 + 0x98),*(undefined4 *)(param_1 + 0xa0),
                          *(undefined4 *)(param_1 + 0xa4),*(undefined4 *)(param_1 + 0x9c));
  for (local_24 = 0; local_24 < local_50; local_24 = local_24 + 2) {
    if (*(short *)(*(int *)(param_1 + 0x98) + local_24) != 0) {
      if ((*(byte *)(*(int *)(param_1 + 0x98) + 1 + local_24) & 0xc0) == 0) {
        FUN_00401340();
        FUN_00401340();
      }
      else if ((*(byte *)(*(int *)(param_1 + 0x98) + 1 + local_24) & 0xc0) == 0x40) {
        FUN_00401340();
        FUN_00401340();
        *(byte *)(local_24 + 1 + *(int *)(param_1 + 0x98)) =
             *(byte *)(*(int *)(param_1 + 0x98) + 1 + local_24) & 0x3f;
      }
      else if ((*(byte *)(*(int *)(param_1 + 0x98) + 1 + local_24) & 0xc0) == 0x80) {
        FUN_00401340();
        FUN_00401340();
        *(byte *)(local_24 + 1 + *(int *)(param_1 + 0x98)) =
             *(byte *)(*(int *)(param_1 + 0x98) + 1 + local_24) & 0x3f;
      }
      else if ((*(byte *)(*(int *)(param_1 + 0x98) + 1 + local_24) & 0xc0) == 0xc0) {
        FUN_00401340();
        FUN_00401340();
        *(byte *)(local_24 + 1 + *(int *)(param_1 + 0x98)) =
             *(byte *)(*(int *)(param_1 + 0x98) + 1 + local_24) & 0x3f;
      }
      FUN_004019a0(local_54);
      FUN_00413d70();
      FUN_00413d70();
      iVar2 = FUN_00413db0();
      if ((iVar2 == 0) || (iVar2 = FUN_00413db0(), iVar2 == 0)) {
        FUN_004019a0(local_54);
        FUN_00413d70();
        FUN_004019a0(local_54);
        FUN_00413d70();
        FUN_004019a0(local_54);
        FUN_00413d70();
      }
      FUN_004015c0();
      local_14 = FUN_00413fc0();
      if (local_14 == -1) {
        FUN_00413d90();
      }
      else {
        local_28 = FUN_00413fc0();
        if (local_28 != -1) {
          local_1c = local_14 + 6;
          FUN_00414040(local_68);
          local_8._0_1_ = 7;
          FUN_004149e0();
          local_8 = CONCAT31(local_8._1_3_,6);
          FUN_00401320();
          FUN_00413d90();
          FUN_00413d70();
        }
      }
      FUN_00414940(local_58);
      FUN_00432540();
    }
  }
  local_18 = FUN_004327a0();
  FUN_004019a0(local_54);
  FUN_00414940(local_54);
  FUN_00432540();
  local_8._0_1_ = 5;
  FUN_00401320();
  local_8._0_1_ = 4;
  FUN_00401320();
  local_8._0_1_ = 2;
  FUN_00401320();
  local_8._0_1_ = 1;
  CFile::~CFile(local_44);
  local_8 = (uint)local_8._1_3_ << 8;
  FUN_00401320();
  local_8 = 0xffffffff;
  FUN_00401320();
  *unaff_FS_OFFSET = local_10;
  return 1;
}

