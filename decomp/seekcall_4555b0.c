
void __fastcall FUN_004555b0(CWnd *param_1)

{
  uint uVar1;
  undefined4 uVar2;
  int iVar3;
  CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_> *pCVar4;
  int *unaff_FS_OFFSET;
  undefined4 uVar5;
  undefined4 uVar6;
  CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_> local_60 [4];
  CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_> local_5c [4];
  CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_> local_58 [4];
  CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_> local_54 [4];
  CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_> local_50 [8];
  int local_48;
  CFile local_3c [16];
  int local_2c;
  int local_18;
  int local_10;
  undefined1 *puStack_c;
  undefined4 local_8;
  
  local_8 = 0xffffffff;
  puStack_c = &LAB_0063cc26;
  local_10 = *unaff_FS_OFFSET;
  uVar1 = DAT_006c34ec ^ (uint)(local_3c + 0x38);
  *unaff_FS_OFFSET = (int)&local_10;
  CFile::CFile(local_3c);
  local_8 = 0;
  CStringT<>(uVar1);
  local_8 = CONCAT31(local_8._1_3_,1);
  CWnd::UpdateData(param_1,1);
  local_48 = 0;
  local_18 = 0;
  local_2c = FUN_00417e40(0x3b,0);
  while (0 < local_2c) {
    local_48 = local_2c + 1;
    local_18 = local_18 + 1;
    local_2c = FUN_00417e40(0x3b,local_48);
  }
  if (local_18 == 3) {
    local_48 = 0;
    local_18 = 0;
    local_2c = FUN_00417e40(0x3b,0);
    while (0 < local_2c) {
      local_48 = local_2c + 1;
      local_18 = local_18 + 1;
      local_2c = FUN_00417e40(0x3b,local_48);
    }
    if (local_18 == 2) {
      local_48 = 0;
      local_18 = 0;
      local_2c = FUN_00417e40(0x3b,0);
      while (0 < local_2c) {
        local_48 = local_2c + 1;
        local_18 = local_18 + 1;
        local_2c = FUN_00417e40(0x3b,local_48);
      }
      if (local_18 == 2) {
        local_48 = 0;
        local_18 = 0;
        local_2c = FUN_00417e40(0x3b,0);
        while (0 < local_2c) {
          local_48 = local_2c + 1;
          local_18 = local_18 + 1;
          local_2c = FUN_00417e40(0x3b,local_48);
        }
        if ((local_18 == 3) || (local_18 == 1)) {
          if (*(uint *)(param_1 + 0x88) >> 8 == 0x1b) {
            uVar2 = ATL::operator+(local_50,(char *)(param_1 + 0x7c));
            local_8._0_1_ = 2;
            FUN_004149e0(uVar2);
            local_8 = CONCAT31(local_8._1_3_,1);
            FUN_00401320();
          }
          else {
            uVar2 = ATL::operator+(local_54,(char *)(param_1 + 0x7c));
            local_8._0_1_ = 3;
            FUN_004149e0(uVar2);
            local_8 = CONCAT31(local_8._1_3_,1);
            FUN_00401320();
          }
          uVar6 = 0;
          uVar5 = 0x2002;
          uVar2 = FUN_004015c0(0x2002,0);
          iVar3 = FUN_00601f46(uVar2,uVar5,uVar6);
          if (iVar3 == 0) {
            FUN_005fa377(&DAT_0065e0b8,&DAT_0065e0ac,0x10);
            local_8 = local_8 & 0xffffff00;
            FUN_00401320();
            local_8 = 0xffffffff;
            CFile::~CFile(local_3c);
          }
          else {
            Empty();
            pCVar4 = (CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_> *)
                     ATL::operator+(local_58,(CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_>
                                              *)(param_1 + 0xec));
            local_8._0_1_ = 4;
            pCVar4 = (CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_> *)
                     ATL::operator+(local_5c,pCVar4);
            local_8._0_1_ = 5;
            uVar2 = ATL::operator+(local_60,pCVar4);
            local_8._0_1_ = 6;
            FUN_004149e0(uVar2);
            local_8._0_1_ = 5;
            FUN_00401320();
            local_8._0_1_ = 4;
            FUN_00401320();
            local_8._0_1_ = 1;
            FUN_00401320();
            FUN_00413d90(&DAT_0065e0c8);
            CFile::SeekToEnd(local_3c);
            uVar2 = FUN_004015a0();
            uVar5 = FUN_004015c0(uVar2);
            FUN_006018d8(uVar5,uVar2);
            FUN_006019be();
            FUN_00601b28();
            param_1[0x80] = (CWnd)0x1;
            FUN_005fa377(&DAT_0065e0d8,&DAT_0065e0cc,0x40);
            local_8 = (uint)local_8._1_3_ << 8;
            FUN_00401320();
            local_8 = 0xffffffff;
            CFile::~CFile(local_3c);
          }
        }
        else {
          FUN_005fa377(&DAT_0065e078,&DAT_0065e070,0x10);
          local_8 = local_8 & 0xffffff00;
          FUN_00401320();
          local_8 = 0xffffffff;
          CFile::~CFile(local_3c);
        }
      }
      else {
        FUN_005fa377(&DAT_0065e054,&DAT_0065e04c,0x10);
        local_8 = local_8 & 0xffffff00;
        FUN_00401320();
        local_8 = 0xffffffff;
        CFile::~CFile(local_3c);
      }
    }
    else {
      FUN_005fa377(&DAT_0065e030,&DAT_0065e028,0x10);
      local_8 = local_8 & 0xffffff00;
      FUN_00401320();
      local_8 = 0xffffffff;
      CFile::~CFile(local_3c);
    }
  }
  else {
    FUN_005fa377(&DAT_0065e00c,&DAT_0065e004,0x10);
    local_8 = local_8 & 0xffffff00;
    FUN_00401320();
    local_8 = 0xffffffff;
    CFile::~CFile(local_3c);
  }
  *unaff_FS_OFFSET = local_10;
  return;
}

