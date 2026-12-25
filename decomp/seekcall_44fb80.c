
void __fastcall FUN_0044fb80(CWnd *param_1)

{
  char cVar1;
  uint uVar2;
  undefined4 uVar3;
  int iVar4;
  CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_> *pCVar5;
  char *pcVar6;
  int *unaff_FS_OFFSET;
  __uint64 _Var7;
  undefined4 uVar8;
  undefined4 uVar9;
  CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_> local_74 [4];
  CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_> local_70 [4];
  CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_> local_6c [4];
  CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_> local_68 [4];
  char local_64 [4];
  void *local_60;
  void *local_5c;
  CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_> local_58 [4];
  CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_> local_54 [4];
  CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_> local_50 [4];
  void *local_4c;
  uint local_48;
  void *local_44;
  CFile local_3c [20];
  int local_28;
  uint local_24;
  int local_20;
  uint local_1c;
  uint local_18;
  uint local_14;
  int local_10;
  undefined1 *puStack_c;
  undefined4 local_8;
  
  local_8 = 0xffffffff;
  puStack_c = &LAB_0063c77f;
  local_10 = *unaff_FS_OFFSET;
  uVar2 = DAT_006c34ec ^ (uint)(local_3c + 0x38);
  *unaff_FS_OFFSET = (int)&local_10;
  CFile::CFile(local_3c);
  local_8 = 0;
  CStringT<>(uVar2);
  local_8 = CONCAT31(local_8._1_3_,1);
  CWnd::UpdateData(param_1,1);
  local_48 = 0;
  if (*(int *)(param_1 + 0x1e8) == 1) {
    FUN_00451d70(0,0x31);
  }
  FUN_004149e0(param_1 + 0x19c);
  FUN_004149e0(param_1 + 0x1ac);
  FUN_004149e0(param_1 + 0x1a8);
  FUN_004149e0(param_1 + 0x1a4);
  FUN_004149e0(param_1 + 0x1a0);
  FUN_004149e0(param_1 + 0x1c0);
  FUN_004149e0(param_1 + 0x1b8);
  FUN_004149e0(param_1 + 0x1bc);
  FUN_004149e0(param_1 + 0x1c8);
  FUN_004149e0(param_1 + 0x1c4);
  FUN_004149e0(param_1 + 0x1d0);
  FUN_004149e0(param_1 + 0x1cc);
  FUN_004149e0(param_1 + 0x1dc);
  FUN_004149e0(param_1 + 0x1d4);
  FUN_004149e0(param_1 + 0x1e0);
  FUN_004149e0(param_1 + 0x1d8);
  if ((*(uint *)(param_1 + 0x78) >> 8 & 0xff) == 0x21) {
    FUN_004149e0(param_1 + 0x19c);
    FUN_004149e0(param_1 + 0x1ac);
    FUN_004149e0(param_1 + 0x1a8);
    FUN_004149e0(param_1 + 0x1a4);
    FUN_004149e0(param_1 + 0x1a0);
    FUN_004149e0(param_1 + 0x1c0);
    FUN_004149e0(param_1 + 0x1b8);
    FUN_004149e0(param_1 + 0x1bc);
    FUN_004149e0(param_1 + 0x1d0);
    FUN_004149e0(param_1 + 0x1cc);
    FUN_004149e0(param_1 + 0x1dc);
    FUN_004149e0(param_1 + 0x1d4);
    FUN_004149e0(param_1 + 0x1e0);
    FUN_004149e0(param_1 + 0x1d8);
  }
  local_14 = FUN_004015a0();
  if ((local_14 < 10) || (0x19 < local_14)) {
    FUN_005fa377(&DAT_0065d028,&DAT_0065d01c,0x10);
    local_8 = local_8 & 0xffffff00;
    FUN_00401320();
    local_8 = 0xffffffff;
    CFile::~CFile(local_3c);
  }
  else {
    local_14 = FUN_004015a0();
    if ((local_14 < 10) || (10 < local_14)) {
      FUN_005fa377(&DAT_0065d078,&DAT_0065d06c,0x10);
      local_8 = local_8 & 0xffffff00;
      FUN_00401320();
      local_8 = 0xffffffff;
      CFile::~CFile(local_3c);
    }
    else {
      local_14 = FUN_004015a0();
      if ((local_14 < 8) || (8 < local_14)) {
        FUN_005fa377(&DAT_0065d0bc,&DAT_0065d0b0,0x10);
        local_8 = local_8 & 0xffffff00;
        FUN_00401320();
        local_8 = 0xffffffff;
        CFile::~CFile(local_3c);
      }
      else {
        local_14 = FUN_004015a0();
        if ((local_14 < 8) || (8 < local_14)) {
          FUN_005fa377(&DAT_0065d104,&DAT_0065d0f8,0x10);
          local_8 = local_8 & 0xffffff00;
          FUN_00401320();
          local_8 = 0xffffffff;
          CFile::~CFile(local_3c);
        }
        else {
          local_14 = FUN_004015a0();
          if ((local_14 < 8) || (8 < local_14)) {
            FUN_005fa377(&DAT_0065d14c,&DAT_0065d140,0x10);
            local_8 = local_8 & 0xffffff00;
            FUN_00401320();
            local_8 = 0xffffffff;
            CFile::~CFile(local_3c);
          }
          else {
            local_48 = 5;
            local_14 = FUN_004015a0();
            if (local_14 != 0) {
              if ((local_14 < 8) || (8 < local_14)) {
                FUN_005fa377(&DAT_0065d190,&DAT_0065d184,0x10);
                local_8 = local_8 & 0xffffff00;
                FUN_00401320();
                local_8 = 0xffffffff;
                CFile::~CFile(local_3c);
                goto LAB_00450aee;
              }
              local_14 = FUN_004015a0();
              if ((local_14 < 8) || (8 < local_14)) {
                FUN_005fa377(&DAT_0065d1d8,&DAT_0065d1cc,0x10);
                local_8 = local_8 & 0xffffff00;
                FUN_00401320();
                local_8 = 0xffffffff;
                CFile::~CFile(local_3c);
                goto LAB_00450aee;
              }
              local_14 = FUN_004015a0();
              if ((local_14 < 8) || (8 < local_14)) {
                FUN_005fa377(&DAT_0065d220,&DAT_0065d214,0x10);
                local_8 = local_8 & 0xffffff00;
                FUN_00401320();
                local_8 = 0xffffffff;
                CFile::~CFile(local_3c);
                goto LAB_00450aee;
              }
              local_48 = local_48 + 3;
            }
            local_28 = FUN_004015a0();
            if ((local_28 == 0) || ((7 < local_14 && (local_14 < 9)))) {
              local_14 = FUN_004015a0();
              if (local_14 != 0) {
                if ((local_14 < 8) || (8 < local_14)) {
                  FUN_005fa377(&DAT_0065d2ac,&DAT_0065d2a0,0x10);
                  local_8 = local_8 & 0xffffff00;
                  FUN_00401320();
                  local_8 = 0xffffffff;
                  CFile::~CFile(local_3c);
                  goto LAB_00450aee;
                }
                local_14 = FUN_004015a0();
                if ((local_14 < 8) || (8 < local_14)) {
                  FUN_005fa377(&DAT_0065d2f0,&DAT_0065d2e4,0x10);
                  local_8 = local_8 & 0xffffff00;
                  FUN_00401320();
                  local_8 = 0xffffffff;
                  CFile::~CFile(local_3c);
                  goto LAB_00450aee;
                }
                local_48 = local_48 + 2;
              }
              if ((*(uint *)(param_1 + 0x78) >> 8 & 0xff) == 0x21) {
                FUN_00401340("00000000");
                FUN_00401340("00000000");
              }
              local_14 = FUN_004015a0();
              if (local_14 != 0) {
                if ((local_14 < 8) || (8 < local_14)) {
                  FUN_005fa377(&DAT_0065d34c,&DAT_0065d340,0x10);
                  local_8 = local_8 & 0xffffff00;
                  FUN_00401320();
                  local_8 = 0xffffffff;
                  CFile::~CFile(local_3c);
                  goto LAB_00450aee;
                }
                local_14 = FUN_004015a0();
                if ((local_14 < 8) || (8 < local_14)) {
                  FUN_005fa377(&DAT_0065d398,&DAT_0065d38c,0x10);
                  local_8 = local_8 & 0xffffff00;
                  FUN_00401320();
                  local_8 = 0xffffffff;
                  CFile::~CFile(local_3c);
                  goto LAB_00450aee;
                }
                local_14 = FUN_004015a0();
                if ((local_14 < 8) || (8 < local_14)) {
                  FUN_005fa377(&DAT_0065d3e0,&DAT_0065d3d4,0x10);
                  local_8 = local_8 & 0xffffff00;
                  FUN_00401320();
                  local_8 = 0xffffffff;
                  CFile::~CFile(local_3c);
                  goto LAB_00450aee;
                }
                local_14 = FUN_004015a0();
                if ((local_14 < 8) || (8 < local_14)) {
                  FUN_005fa377(&DAT_0065d424,&DAT_0065d418,0x10);
                  local_8 = local_8 & 0xffffff00;
                  FUN_00401320();
                  local_8 = 0xffffffff;
                  CFile::~CFile(local_3c);
                  goto LAB_00450aee;
                }
                local_48 = local_48 + 2;
              }
              local_14 = FUN_004015a0();
              if (local_14 != 0) {
                if ((local_14 < 8) || (8 < local_14)) {
                  FUN_005fa377(&DAT_0065d468,&DAT_0065d45c,0x10);
                  local_8 = local_8 & 0xffffff00;
                  FUN_00401320();
                  local_8 = 0xffffffff;
                  CFile::~CFile(local_3c);
                  goto LAB_00450aee;
                }
                local_14 = FUN_004015a0();
                if ((local_14 < 8) || (8 < local_14)) {
                  FUN_005fa377(&DAT_0065d4b4,&DAT_0065d4a8,0x10);
                  local_8 = local_8 & 0xffffff00;
                  FUN_00401320();
                  local_8 = 0xffffffff;
                  CFile::~CFile(local_3c);
                  goto LAB_00450aee;
                }
                local_48 = local_48 + 2;
              }
              local_14 = FUN_004015a0();
              if (local_14 != 0) {
                if ((local_14 < 8) || (8 < local_14)) {
                  FUN_005fa377(&DAT_0065d500,&DAT_0065d4f4,0x10);
                  local_8 = local_8 & 0xffffff00;
                  FUN_00401320();
                  local_8 = 0xffffffff;
                  CFile::~CFile(local_3c);
                  goto LAB_00450aee;
                }
                local_14 = FUN_004015a0();
                if ((local_14 < 8) || (8 < local_14)) {
                  FUN_005fa377(&DAT_0065d54c,&DAT_0065d540,0x10);
                  local_8 = local_8 & 0xffffff00;
                  FUN_00401320();
                  local_8 = 0xffffffff;
                  CFile::~CFile(local_3c);
                  goto LAB_00450aee;
                }
                local_48 = local_48 + 2;
              }
              if ((*(uint *)(param_1 + 0x78) >> 8 & 0xff) == 0x21) {
                uVar3 = ATL::operator+(local_50,(char *)(param_1 + 0xd8));
                local_8._0_1_ = 2;
                FUN_004149e0(uVar3);
                local_8 = CONCAT31(local_8._1_3_,1);
                FUN_00401320();
              }
              else if (*(int *)(param_1 + 0x78) == 0x130a) {
                uVar3 = ATL::operator+(local_54,(char *)(param_1 + 0xd8));
                local_8._0_1_ = 3;
                FUN_004149e0(uVar3);
                local_8 = CONCAT31(local_8._1_3_,1);
                FUN_00401320();
              }
              else {
                uVar3 = ATL::operator+(local_58,(char *)(param_1 + 0xd8));
                local_8._0_1_ = 4;
                FUN_004149e0(uVar3);
                local_8 = CONCAT31(local_8._1_3_,1);
                FUN_00401320();
              }
              uVar9 = 0;
              uVar8 = 0x2002;
              uVar3 = FUN_004015c0(0x2002,0);
              iVar4 = FUN_00601f46(uVar3,uVar8,uVar9);
              if (iVar4 == 0) {
                FUN_005fa377(&DAT_0065d5c4,&DAT_0065d5b8,0x10);
                local_8 = local_8 & 0xffffff00;
                FUN_00401320();
                local_8 = 0xffffffff;
                CFile::~CFile(local_3c);
              }
              else {
                CFile::SeekToBegin(local_3c);
                _Var7 = CFile::GetLength(local_3c);
                local_18 = (uint)_Var7;
                local_5c = operator_new(local_18);
                local_44 = local_5c;
                FUN_00601898(local_5c,local_18);
                cVar1 = FUN_004514b0(local_44,local_18,&local_24,&local_20);
                if (cVar1 != '\0') {
                  if (local_24 < local_48) {
                    local_60 = operator_new(local_18 - local_20);
                    local_4c = local_60;
                    FUN_00601923(local_20,0,0);
                    FUN_00601898(local_4c,local_18 - local_20);
                    FUN_00601923(local_20,0,0);
                    for (local_1c = local_24; local_1c < local_48; local_1c = local_1c + 1) {
                      uVar3 = ATL::operator+(local_64,(
                                                  CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_>
                                                  *)&DAT_0065d5d4);
                      local_8._0_1_ = 5;
                      FUN_004149e0(uVar3);
                      local_8 = CONCAT31(local_8._1_3_,1);
                      FUN_00401320();
                      uVar3 = FUN_004015a0();
                      uVar8 = FUN_004015c0(uVar3);
                      FUN_006018d8(uVar8,uVar3);
                    }
                    FUN_006018d8(local_4c,local_18 - local_20);
                    FUN_006019be();
                    FUN_00601b28();
                    param_1[0xe8] = (CWnd)0x1;
                    FUN_005fa377(&DAT_0065d5e4,&DAT_0065d5d8,0x40);
                    local_8 = local_8 & 0xffffff00;
                    FUN_00401320();
                    local_8 = 0xffffffff;
                    CFile::~CFile(local_3c);
                    goto LAB_00450aee;
                  }
                  if (local_48 == local_24) {
                    FUN_005fa377(&DAT_0065d608,&DAT_0065d5fc,0x40);
                    FUN_00601b28();
                    param_1[0xe8] = (CWnd)0x1;
                    local_8 = local_8 & 0xffffff00;
                    FUN_00401320();
                    local_8 = 0xffffffff;
                    CFile::~CFile(local_3c);
                    goto LAB_00450aee;
                  }
                }
                FUN_00401340("");
                for (local_1c = 0; local_1c < local_48 - 1; local_1c = local_1c + 1) {
                  if ((local_28 == 0) || (local_1c != 5)) {
                    uVar3 = ATL::operator+(local_74,(char *)(*(int *)(param_1 + 0xe4) + local_1c * 4
                                                            ));
                    local_8._0_1_ = 9;
                    FUN_00413d70(uVar3);
                    local_8 = CONCAT31(local_8._1_3_,1);
                    FUN_00401320();
                  }
                  else {
                    pCVar5 = (CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_>
                              *)ATL::operator+(local_68,(char *)(*(int *)(param_1 + 0xe4) + 0x14));
                    local_8._0_1_ = 6;
                    pcVar6 = (char *)ATL::operator+(local_6c,pCVar5);
                    local_8._0_1_ = 7;
                    uVar3 = ATL::operator+(local_70,pcVar6);
                    local_8._0_1_ = 8;
                    FUN_00413d70(uVar3);
                    local_8._0_1_ = 7;
                    FUN_00401320();
                    local_8._0_1_ = 6;
                    FUN_00401320();
                    local_8 = CONCAT31(local_8._1_3_,1);
                    FUN_00401320();
                  }
                }
                FUN_00413d70(*(int *)(param_1 + 0xe4) + -4 + local_48 * 4);
                FUN_00413d90(&DAT_0065d63c);
                CFile::SeekToEnd(local_3c);
                uVar3 = FUN_004015a0();
                uVar8 = FUN_004015c0(uVar3);
                FUN_006018d8(uVar8,uVar3);
                FUN_006019be();
                FUN_00601b28();
                param_1[0xe8] = (CWnd)0x1;
                FUN_005fa377(&DAT_0065d64c,&DAT_0065d640,0x40);
                local_8 = local_8 & 0xffffff00;
                FUN_00401320();
                local_8 = 0xffffffff;
                CFile::~CFile(local_3c);
              }
            }
            else {
              FUN_005fa377(&DAT_0065d264,&DAT_0065d258,0x10);
              local_8 = local_8 & 0xffffff00;
              FUN_00401320();
              local_8 = 0xffffffff;
              CFile::~CFile(local_3c);
            }
          }
        }
      }
    }
  }
LAB_00450aee:
  *unaff_FS_OFFSET = local_10;
  return;
}

