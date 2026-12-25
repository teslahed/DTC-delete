
/* WARNING: Removing unreachable block (ram,0x004f334b) */

void __fastcall FUN_004efa60(CWnd *param_1)

{
  uint uVar1;
  char cVar2;
  CWnd *this;
  int *unaff_FS_OFFSET;
  int iVar3;
  uint local_218;
  undefined1 local_210;
  undefined1 local_20f;
  undefined2 local_20e;
  int local_118;
  undefined1 local_110;
  undefined1 local_10f [247];
  uint local_18;
  int local_10;
  undefined1 *puStack_c;
  undefined4 local_8;
  
  local_8 = 0xffffffff;
  puStack_c = &LAB_00643b95;
  local_10 = *unaff_FS_OFFSET;
  local_18 = DAT_006c34ec ^ (uint)(local_10f + 0x10b);
  *unaff_FS_OFFSET = (int)&local_10;
  CStringT<>();
  local_8 = 0;
  local_110 = 0;
  _memset(local_10f,0,0xf1);
  local_210 = 0;
  _memset(&local_20f,0,0xf1);
  CWnd::UpdateData(param_1,1);
  local_20e = *(undefined2 *)(param_1 + 0xe64);
  cVar2 = FUN_00401a80();
  if (cVar2 != '\0') {
    CStringT<>();
    local_8._0_1_ = 1;
    CStringT<>();
    local_8._0_1_ = 2;
    CStringT<>();
    local_8._0_1_ = 3;
    CStringT<>(&DAT_0066f2c4);
    local_8 = (uint)local_8._1_3_ << 8;
    FUN_0040e090(DAT_006d0d05);
    local_8 = 0xffffffff;
    FUN_00401320();
    goto LAB_004f36e9;
  }
  local_210 = 2;
  local_118 = 0;
  uVar1 = *(uint *)(param_1 + 0xe64);
  if (uVar1 < 0x1b02) {
    if (uVar1 == 0x1b01) {
      iVar3 = FUN_00401e00(&local_210,&local_110);
      if (iVar3 == 0) {
        local_8 = 0xffffffff;
        FUN_00401320();
        goto LAB_004f36e9;
      }
      FUN_004d9970();
      FUN_004d9ac0();
    }
    else {
      switch(uVar1) {
      case 0xf01:
        iVar3 = FUN_00401e00(&local_210,&local_110);
        if (iVar3 == 0) {
          local_8 = 0xffffffff;
          FUN_00401320();
          goto LAB_004f36e9;
        }
        FUN_004cc580();
        break;
      case 0xf02:
        FUN_004cf560();
        break;
      case 0xf03:
        iVar3 = FUN_00401e00(&local_210,&local_110);
        if (iVar3 == 0) {
          local_8 = 0xffffffff;
          FUN_00401320();
          goto LAB_004f36e9;
        }
        FUN_004fba60();
        break;
      case 0xf04:
        FUN_004fcc20();
        break;
      case 0xf05:
        iVar3 = FUN_00401e00(&local_210,&local_110);
        if (iVar3 == 0) {
          local_8 = 0xffffffff;
          FUN_00401320();
          goto LAB_004f36e9;
        }
        FUN_004d56d0();
        break;
      case 0xf06:
        FUN_004e1780();
        break;
      case 0xf07:
        FUN_004e3a10();
        break;
      case 0xf08:
        FUN_004e8b00();
        break;
      case 0xf09:
        FUN_004ed780();
        break;
      case 0xf0a:
        iVar3 = FUN_00413db0();
        if (iVar3 == 0) {
          iVar3 = FUN_00401e00(&local_210,&local_110);
          if (iVar3 == 0) {
            local_8 = 0xffffffff;
            FUN_00401320();
            goto LAB_004f36e9;
          }
          FUN_004e41b0();
        }
        else {
          iVar3 = FUN_00401e00(&local_210,&local_110);
          if (iVar3 == 0) {
            local_8 = 0xffffffff;
            FUN_00401320();
            goto LAB_004f36e9;
          }
          FUN_004e41b0();
        }
        break;
      case 0xf0b:
        FUN_00414940();
        cVar2 = FUN_00410c50();
        if (cVar2 == '\0') {
          local_8 = 0xffffffff;
          FUN_00401320();
          goto LAB_004f36e9;
        }
        FUN_004e41b0();
        break;
      case 0xf0c:
        iVar3 = FUN_00413db0();
        if (iVar3 == 0) {
          iVar3 = FUN_00401e00(&local_210,&local_110);
          if (iVar3 == 0) {
            local_8 = 0xffffffff;
            FUN_00401320();
            goto LAB_004f36e9;
          }
          FUN_004e29d0();
        }
        else {
          iVar3 = FUN_00401e00(&local_210,&local_110);
          if (iVar3 == 0) {
            local_8 = 0xffffffff;
            FUN_00401320();
            goto LAB_004f36e9;
          }
          FUN_004e29d0();
        }
        break;
      case 0xf0d:
        FUN_00414940();
        cVar2 = FUN_00410c50();
        if (cVar2 == '\0') {
          local_8 = 0xffffffff;
          FUN_00401320();
          goto LAB_004f36e9;
        }
        FUN_004e29d0();
        break;
      case 0xf0e:
        iVar3 = FUN_00401e00(&local_210,&local_110);
        if (iVar3 == 0) {
          local_8 = 0xffffffff;
          FUN_00401320();
          goto LAB_004f36e9;
        }
        FUN_004fdc10();
        break;
      case 0xf0f:
        FUN_00414940();
        cVar2 = FUN_00410c50();
        if (cVar2 == '\0') {
          local_8 = 0xffffffff;
          FUN_00401320();
          goto LAB_004f36e9;
        }
        FUN_00501380();
        break;
      case 0xf10:
        iVar3 = FUN_00401e00(&local_210,&local_110);
        if (iVar3 == 0) {
          local_8 = 0xffffffff;
          FUN_00401320();
          goto LAB_004f36e9;
        }
        FUN_00502e40();
        break;
      case 0xf11:
        iVar3 = FUN_00401e00(&local_210,&local_110);
        if (iVar3 == 0) {
          local_8 = 0xffffffff;
          FUN_00401320();
          goto LAB_004f36e9;
        }
        FUN_00501380();
        break;
      case 0xf12:
        iVar3 = FUN_00401e00(&local_210,&local_110);
        if (iVar3 == 0) {
          local_8 = 0xffffffff;
          FUN_00401320();
          goto LAB_004f36e9;
        }
        FUN_00504f90();
        break;
      case 0xf13:
        iVar3 = FUN_00401e00(&local_210,&local_110);
        if (iVar3 == 0) {
          local_8 = 0xffffffff;
          FUN_00401320();
          goto LAB_004f36e9;
        }
        FUN_00500ba0();
        break;
      case 0xf14:
        iVar3 = FUN_00401e00(&local_210,&local_110);
        if (iVar3 == 0) {
          local_8 = 0xffffffff;
          FUN_00401320();
          goto LAB_004f36e9;
        }
        FUN_004e29d0();
        break;
      case 0xf15:
        iVar3 = FUN_00401e00(&local_210,&local_110);
        if (iVar3 == 0) {
          local_8 = 0xffffffff;
          FUN_00401320();
          goto LAB_004f36e9;
        }
        FUN_004e41b0();
        break;
      case 0xf16:
        FUN_00414940();
        cVar2 = FUN_00410c50();
        if (cVar2 == '\0') {
          local_8 = 0xffffffff;
          FUN_00401320();
          goto LAB_004f36e9;
        }
        FUN_004df570();
        break;
      case 0xf17:
        iVar3 = FUN_00401e00(&local_210,&local_110);
        if (iVar3 == 0) {
          local_8 = 0xffffffff;
          FUN_00401320();
          goto LAB_004f36e9;
        }
        FUN_004df570();
        break;
      case 0xf18:
        iVar3 = FUN_00401e00(&local_210,&local_110);
        if (iVar3 == 0) {
          local_8 = 0xffffffff;
          FUN_00401320();
          goto LAB_004f36e9;
        }
        FUN_004df570();
        break;
      case 0xf19:
        iVar3 = FUN_00401e00(&local_210,&local_110);
        if (iVar3 == 0) {
          local_8 = 0xffffffff;
          FUN_00401320();
          goto LAB_004f36e9;
        }
        FUN_004df570();
        break;
      case 0xf1a:
        iVar3 = FUN_00401e00(&local_210,&local_110);
        if (iVar3 == 0) {
          local_8 = 0xffffffff;
          FUN_00401320();
          goto LAB_004f36e9;
        }
        FUN_004df570();
        break;
      case 0xf1b:
        iVar3 = FUN_00401e00(&local_210,&local_110);
        if (iVar3 == 0) {
          local_8 = 0xffffffff;
          FUN_00401320();
          goto LAB_004f36e9;
        }
        FUN_004d8ac0();
        break;
      case 0xf1c:
        iVar3 = FUN_00401e00(&local_210,&local_110);
        if (iVar3 == 0) {
          local_8 = 0xffffffff;
          FUN_00401320();
          goto LAB_004f36e9;
        }
        FUN_004d90c0();
        break;
      case 0xf1d:
        iVar3 = FUN_00401e00(&local_210,&local_110);
        if (iVar3 == 0) {
          local_8 = 0xffffffff;
          FUN_00401320();
          goto LAB_004f36e9;
        }
        FUN_004d96d0();
        FUN_004d9ac0();
        break;
      case 0xf1e:
        iVar3 = FUN_00401e00(&local_210,&local_110);
        if (iVar3 == 0) {
          local_8 = 0xffffffff;
          FUN_00401320();
          goto LAB_004f36e9;
        }
        FUN_004d9ac0();
        break;
      case 0xf1f:
        FUN_00414940();
        cVar2 = FUN_00410c50();
        if (cVar2 == '\0') {
          local_8 = 0xffffffff;
          FUN_00401320();
          goto LAB_004f36e9;
        }
        FUN_004d9ac0();
        break;
      case 0xf20:
        FUN_00505740();
      }
    }
  }
  else if (uVar1 < 0x2602) {
    if (uVar1 == 0x2601) {
      FUN_004dc750();
    }
    else {
      switch(uVar1) {
      case 0x1b02:
        iVar3 = FUN_00401e00(&local_210,&local_110);
        if (iVar3 == 0) {
          local_8 = 0xffffffff;
          FUN_00401320();
          goto LAB_004f36e9;
        }
        FUN_004d9ac0();
        break;
      case 0x1b03:
        FUN_00414940();
        cVar2 = FUN_00410c50();
        if (cVar2 == '\0') {
          local_8 = 0xffffffff;
          FUN_00401320();
          goto LAB_004f36e9;
        }
        FUN_004d9ac0();
        break;
      case 0x1b04:
        iVar3 = FUN_00401e00(&local_210,&local_110);
        if (iVar3 == 0) {
          local_8 = 0xffffffff;
          FUN_00401320();
          goto LAB_004f36e9;
        }
        FUN_004d9ac0();
        break;
      case 0x1b05:
        iVar3 = FUN_00401e00(&local_210,&local_110);
        if (iVar3 == 0) {
          local_8 = 0xffffffff;
          FUN_00401320();
          goto LAB_004f36e9;
        }
        FUN_004d9ac0();
        break;
      case 0x1b06:
        FUN_00414940();
        cVar2 = FUN_00410c50();
        if (cVar2 == '\0') {
          local_8 = 0xffffffff;
          FUN_00401320();
          goto LAB_004f36e9;
        }
        FUN_004d9ac0();
        break;
      case 0x1b07:
        iVar3 = FUN_00401e00(&local_210,&local_110);
        if (iVar3 == 0) {
          local_8 = 0xffffffff;
          FUN_00401320();
          goto LAB_004f36e9;
        }
        FUN_004d1620();
        if (local_118 == 0) {
          FUN_004d2da0();
        }
        break;
      case 0x1b08:
        iVar3 = FUN_00401e00(&local_210,&local_110);
        if (iVar3 == 0) {
          local_8 = 0xffffffff;
          FUN_00401320();
          goto LAB_004f36e9;
        }
        FUN_004d2ac0();
        if (local_118 == 0) {
          FUN_004d2da0();
        }
        break;
      case 0x1b09:
        FUN_00414940();
        cVar2 = FUN_00410c50();
        if (cVar2 == '\0') {
          local_8 = 0xffffffff;
          FUN_00401320();
          goto LAB_004f36e9;
        }
        FUN_004d2ac0();
        break;
      case 0x1b0a:
        iVar3 = FUN_00401e00(&local_210,&local_110);
        if (iVar3 == 0) {
          local_8 = 0xffffffff;
          FUN_00401320();
          goto LAB_004f36e9;
        }
        FUN_00505fa0();
        break;
      case 0x1b0b:
        iVar3 = FUN_00401e00(&local_210,&local_110);
        if (iVar3 == 0) {
          local_8 = 0xffffffff;
          FUN_00401320();
          goto LAB_004f36e9;
        }
        FUN_00505fa0();
        break;
      case 0x1b0c:
        FUN_00414940();
        cVar2 = FUN_00410c50();
        if (cVar2 == '\0') {
          local_8 = 0xffffffff;
          FUN_00401320();
          goto LAB_004f36e9;
        }
        FUN_00505fa0();
        break;
      case 0x1b0d:
        iVar3 = FUN_00401e00(&local_210,&local_110);
        if (iVar3 == 0) {
          local_8 = 0xffffffff;
          FUN_00401320();
          goto LAB_004f36e9;
        }
        FUN_00506990();
        break;
      case 0x1b0e:
        iVar3 = FUN_00401e00(&local_210,&local_110);
        if (iVar3 == 0) {
          local_8 = 0xffffffff;
          FUN_00401320();
          goto LAB_004f36e9;
        }
        FUN_00506990();
        break;
      case 0x1b0f:
        FUN_00414940();
        cVar2 = FUN_00410c50();
        if (cVar2 == '\0') {
          local_8 = 0xffffffff;
          FUN_00401320();
          goto LAB_004f36e9;
        }
        FUN_00506990();
        break;
      case 0x1b10:
        iVar3 = FUN_00401e00(&local_210,&local_110);
        if (iVar3 == 0) {
          local_8 = 0xffffffff;
          FUN_00401320();
          goto LAB_004f36e9;
        }
        FUN_004e46e0();
        break;
      case 0x1b11:
        iVar3 = FUN_00401e00(&local_210,&local_110);
        if (iVar3 == 0) {
          local_8 = 0xffffffff;
          FUN_00401320();
          goto LAB_004f36e9;
        }
        FUN_004e46e0();
        break;
      case 0x1b12:
        FUN_00414940();
        cVar2 = FUN_00410c50();
        if (cVar2 == '\0') {
          local_8 = 0xffffffff;
          FUN_00401320();
          goto LAB_004f36e9;
        }
        FUN_004e46e0();
        break;
      case 0x1b13:
        iVar3 = FUN_00401e00(&local_210,&local_110);
        if (iVar3 == 0) {
          local_8 = 0xffffffff;
          FUN_00401320();
          goto LAB_004f36e9;
        }
        FUN_0050b820();
        break;
      case 0x1b14:
        iVar3 = FUN_00401e00(&local_210,&local_110);
        if (iVar3 == 0) {
          local_8 = 0xffffffff;
          FUN_00401320();
          goto LAB_004f36e9;
        }
        FUN_00509810();
        if (local_118 != 0) {
          FUN_004e46e0();
        }
        break;
      case 0x1b15:
        iVar3 = FUN_00401e00(&local_210,&local_110);
        if (iVar3 == 0) {
          local_8 = 0xffffffff;
          FUN_00401320();
          goto LAB_004f36e9;
        }
        FUN_00509a70();
        if (local_118 != 0) {
          FUN_004e4c50();
        }
        break;
      case 0x1b16:
        iVar3 = FUN_00413db0();
        if (iVar3 == 0) {
          iVar3 = FUN_00401e00(&local_210,&local_110);
          if (iVar3 == 0) {
            local_8 = 0xffffffff;
            FUN_00401320();
            goto LAB_004f36e9;
          }
          FUN_004e4c50();
        }
        else {
          iVar3 = FUN_00401e00(&local_210,&local_110);
          if (iVar3 == 0) {
            local_8 = 0xffffffff;
            FUN_00401320();
            goto LAB_004f36e9;
          }
          FUN_004e4c50();
        }
        break;
      case 0x1b17:
        iVar3 = FUN_00401e00(&local_210,&local_110);
        if (iVar3 == 0) {
          local_8 = 0xffffffff;
          FUN_00401320();
          goto LAB_004f36e9;
        }
        FUN_004e4c50();
        break;
      case 0x1b18:
        FUN_00414940();
        cVar2 = FUN_00410c50();
        if (cVar2 == '\0') {
          local_8 = 0xffffffff;
          FUN_00401320();
          goto LAB_004f36e9;
        }
        FUN_004e4c50();
        break;
      case 0x1b19:
        iVar3 = FUN_00401e00(&local_210,&local_110);
        if (iVar3 == 0) {
          local_8 = 0xffffffff;
          FUN_00401320();
          goto LAB_004f36e9;
        }
        local_118 = FUN_005103e0();
        FUN_00510b70();
        if (0 < local_118) {
          CWnd::GetDlgItem(param_1,0x3fa);
          FUN_005fe755();
          *(undefined4 *)(param_1 + 0xea8) = 0xff;
          CStringT<>();
          local_8._0_1_ = 0x18;
          CStringT<>(&DAT_0066f50c);
          local_8 = (uint)local_8._1_3_ << 8;
          FUN_00401d50(DAT_006d0d05);
          CStringT<>();
          local_8._0_1_ = 0x19;
          CStringT<>();
          local_8._0_1_ = 0x1a;
          CStringT<>();
          local_8._0_1_ = 0x1b;
          CStringT<>(&DAT_0066f54c);
          local_8 = (uint)local_8._1_3_ << 8;
          FUN_0040e090(DAT_006d0d05);
        }
        break;
      case 0x1b1a:
        iVar3 = FUN_00401e00(&local_210,&local_110);
        if (iVar3 == 0) {
          local_8 = 0xffffffff;
          FUN_00401320();
          goto LAB_004f36e9;
        }
        local_118 = FUN_005103e0();
        FUN_00510990();
        if (0 < local_118) {
          CWnd::GetDlgItem(param_1,0x3fa);
          FUN_005fe755();
          *(undefined4 *)(param_1 + 0xea8) = 0xff;
          CStringT<>();
          local_8._0_1_ = 0x1c;
          CStringT<>(&DAT_0066f578);
          local_8 = (uint)local_8._1_3_ << 8;
          FUN_00401d50(DAT_006d0d05);
          CStringT<>();
          local_8._0_1_ = 0x1d;
          CStringT<>();
          local_8._0_1_ = 0x1e;
          CStringT<>();
          local_8._0_1_ = 0x1f;
          CStringT<>(&DAT_0066f5b8);
          local_8 = (uint)local_8._1_3_ << 8;
          FUN_0040e090(DAT_006d0d05);
        }
        break;
      case 0x1b1b:
        iVar3 = FUN_00401e00(&local_210,&local_110);
        if (iVar3 == 0) {
          local_8 = 0xffffffff;
          FUN_00401320();
          goto LAB_004f36e9;
        }
        local_118 = FUN_005103e0();
        FUN_00510c60();
        if (0 < local_118) {
          CWnd::GetDlgItem(param_1,0x3fa);
          FUN_005fe755();
          *(undefined4 *)(param_1 + 0xea8) = 0xff;
          CStringT<>();
          local_8._0_1_ = 0x20;
          CStringT<>(&DAT_0066f5e4);
          local_8 = (uint)local_8._1_3_ << 8;
          FUN_00401d50(DAT_006d0d05);
          CStringT<>();
          local_8._0_1_ = 0x21;
          CStringT<>();
          local_8._0_1_ = 0x22;
          CStringT<>();
          local_8._0_1_ = 0x23;
          CStringT<>(&DAT_0066f624);
          local_8 = (uint)local_8._1_3_ << 8;
          FUN_0040e090(DAT_006d0d05);
        }
        break;
      case 0x1b1c:
        FUN_00414940();
        cVar2 = FUN_00410c50();
        if (cVar2 == '\0') {
          local_8 = 0xffffffff;
          FUN_00401320();
          goto LAB_004f36e9;
        }
        local_118 = FUN_005103e0();
        if (0 < local_118) {
          CWnd::GetDlgItem(param_1,0x3fa);
          FUN_005fe755();
          *(undefined4 *)(param_1 + 0xea8) = 0xff;
          CStringT<>();
          local_8._0_1_ = 0x28;
          CStringT<>(&DAT_0066f6bc);
          local_8 = (uint)local_8._1_3_ << 8;
          FUN_00401d50(DAT_006d0d05);
          CStringT<>();
          local_8._0_1_ = 0x29;
          CStringT<>();
          local_8._0_1_ = 0x2a;
          CStringT<>();
          local_8._0_1_ = 0x2b;
          CStringT<>(&DAT_0066f6fc);
          local_8 = (uint)local_8._1_3_ << 8;
          FUN_0040e090(DAT_006d0d05);
        }
        break;
      case 0x1b1d:
        iVar3 = FUN_00401e00(&local_210,&local_110);
        if (iVar3 == 0) {
          local_8 = 0xffffffff;
          FUN_00401320();
          goto LAB_004f36e9;
        }
        FUN_00505fa0();
        break;
      case 0x1b1e:
        local_118 = FUN_00510d50();
        if (0 < local_118) {
          CWnd::GetDlgItem(param_1,0x3fa);
          FUN_005fe755();
          *(undefined4 *)(param_1 + 0xea8) = 0xff;
          CStringT<>();
          local_8._0_1_ = 0x24;
          CStringT<>(&DAT_0066f650);
          local_8 = (uint)local_8._1_3_ << 8;
          FUN_00401d50(DAT_006d0d05);
          CStringT<>();
          local_8._0_1_ = 0x25;
          CStringT<>();
          local_8._0_1_ = 0x26;
          CStringT<>();
          local_8._0_1_ = 0x27;
          CStringT<>(&DAT_0066f690);
          local_8 = (uint)local_8._1_3_ << 8;
          FUN_0040e090(DAT_006d0d05);
        }
        break;
      case 0x1b1f:
        iVar3 = FUN_00401e00(&local_210,&local_110);
        if (iVar3 == 0) {
          local_8 = 0xffffffff;
          FUN_00401320();
          goto LAB_004f36e9;
        }
        local_118 = FUN_00510580();
        if (0 < local_118) {
          CWnd::GetDlgItem(param_1,0x3fa);
          FUN_005fe755();
          *(undefined4 *)(param_1 + 0xea8) = 0xff;
          CStringT<>();
          local_8._0_1_ = 4;
          CStringT<>(&DAT_0066f2f0);
          local_8 = (uint)local_8._1_3_ << 8;
          FUN_00401d50(DAT_006d0d05);
          CStringT<>();
          local_8._0_1_ = 5;
          CStringT<>();
          local_8._0_1_ = 6;
          CStringT<>();
          local_8._0_1_ = 7;
          CStringT<>(&DAT_0066f330);
          local_8 = (uint)local_8._1_3_ << 8;
          FUN_0040e090(DAT_006d0d05);
        }
        break;
      case 0x1b20:
        FUN_00414940();
        cVar2 = FUN_00410c50();
        if (cVar2 == '\0') {
          local_8 = 0xffffffff;
          FUN_00401320();
          goto LAB_004f36e9;
        }
        local_118 = FUN_00510580();
        if (0 < local_118) {
          CWnd::GetDlgItem(param_1,0x3fa);
          FUN_005fe755();
          *(undefined4 *)(param_1 + 0xea8) = 0xff;
          CStringT<>();
          local_8._0_1_ = 8;
          CStringT<>(&DAT_0066f35c);
          local_8 = (uint)local_8._1_3_ << 8;
          FUN_00401d50(DAT_006d0d05);
          CStringT<>();
          local_8._0_1_ = 9;
          CStringT<>();
          local_8._0_1_ = 10;
          CStringT<>();
          local_8._0_1_ = 0xb;
          CStringT<>(&DAT_0066f39c);
          local_8 = (uint)local_8._1_3_ << 8;
          FUN_0040e090(DAT_006d0d05);
        }
      }
    }
  }
  else {
    switch(uVar1) {
    case 0x2602:
      FUN_004dd040();
      break;
    case 0x2603:
      FUN_00516f80();
      break;
    case 0x2604:
      iVar3 = FUN_00401e00(&local_210,&local_110);
      if (iVar3 == 0) {
        local_8 = 0xffffffff;
        FUN_00401320();
        goto LAB_004f36e9;
      }
      FUN_004fbe00();
      break;
    case 0x2605:
      FUN_00414940();
      cVar2 = FUN_00410c50();
      if (cVar2 == '\0') {
        local_8 = 0xffffffff;
        FUN_00401320();
        goto LAB_004f36e9;
      }
      FUN_004fc180();
      break;
    case 0x2606:
      iVar3 = FUN_00401e00(&local_210,&local_110);
      if (iVar3 == 0) {
        local_8 = 0xffffffff;
        FUN_00401320();
        goto LAB_004f36e9;
      }
      if (*(int *)(param_1 + 0xef4) != 0) {
        *(undefined1 *)(*(int *)(param_1 + 0xf90) + *(int *)(param_1 + 0xef4)) = 0;
      }
      if (*(int *)(param_1 + 0xef8) != 0) {
        *(undefined1 *)(*(int *)(param_1 + 0xf90) + *(int *)(param_1 + 0xef8)) = 0x2c;
      }
      if (*(int *)(param_1 + 0xefc) != 0) {
        *(undefined1 *)(*(int *)(param_1 + 0xf90) + *(int *)(param_1 + 0xefc)) = 1;
      }
      if (*(int *)(param_1 + 0xf00) != 0) {
        *(undefined1 *)(*(int *)(param_1 + 0xf90) + *(int *)(param_1 + 0xf00)) = 0x4a;
        *(undefined1 *)(*(int *)(param_1 + 0xf00) + 1 + *(int *)(param_1 + 0xf90)) = 0x4a;
        *(undefined1 *)(*(int *)(param_1 + 0xf00) + 2 + *(int *)(param_1 + 0xf90)) = 0x4a;
      }
      FUN_004d2ac0();
      for (local_218 = 0x200000; local_218 < *(uint *)(param_1 + 0xeb4); local_218 = local_218 + 1)
      {
        *(undefined1 *)(*(int *)(param_1 + 0xf90) + local_218) = 0xff;
      }
      if (local_118 != 0) {
        CStringT<>();
        local_8._0_1_ = 0x2c;
        CStringT<>();
        local_8._0_1_ = 0x2d;
        CStringT<>();
        local_8._0_1_ = 0x2e;
        CStringT<>("Before installing ECU, be sure to remove connector from IMMO BOX (SMARTRA)!!!");
        local_8 = (uint)local_8._1_3_ << 8;
        FUN_0040e090(DAT_006d0d05);
      }
      break;
    case 0x2607:
      FUN_004e29d0();
      break;
    case 0x2608:
      iVar3 = FUN_00401e00(&local_210,&local_110);
      if (iVar3 == 0) {
        local_8 = 0xffffffff;
        FUN_00401320();
        goto LAB_004f36e9;
      }
      iVar3 = FUN_00401e00(&local_210,&local_110);
      if (iVar3 == 0) {
        local_8 = 0xffffffff;
        FUN_00401320();
        goto LAB_004f36e9;
      }
      FUN_004f72f0();
      local_118 = FUN_00517430();
      iVar3 = FUN_00517430(&LAB_006c0810);
      local_118 = iVar3 + local_118;
      if (local_118 != 0) {
        CStringT<>();
        local_8._0_1_ = 0x3a;
        CStringT<>(&DAT_0066f928);
        local_8 = (uint)local_8._1_3_ << 8;
        FUN_00401d50(DAT_006d0d05);
        CStringT<>();
        local_8._0_1_ = 0x3b;
        CStringT<>();
        local_8._0_1_ = 0x3c;
        CStringT<>();
        local_8._0_1_ = 0x3d;
        CStringT<>(&DAT_0066f968);
        local_8 = (uint)local_8._1_3_ << 8;
        FUN_0040e090(DAT_006d0d05);
        CStringT<>();
        local_8._0_1_ = 0x3e;
        CStringT<>();
        local_8._0_1_ = 0x3f;
        CStringT<>();
        local_8._0_1_ = 0x40;
        CStringT<>(&DAT_0066f9c4);
        local_8 = (uint)local_8._1_3_ << 8;
        FUN_0040e090(DAT_006d0d05);
      }
      break;
    case 0x2609:
      iVar3 = FUN_00401e00(&local_210,&local_110);
      if (iVar3 == 0) {
        local_8 = 0xffffffff;
        FUN_00401320();
        goto LAB_004f36e9;
      }
      iVar3 = FUN_00401e00(&local_210,&local_110);
      if (iVar3 == 0) {
        local_8 = 0xffffffff;
        FUN_00401320();
        goto LAB_004f36e9;
      }
      iVar3 = FUN_00413db0();
      if (iVar3 == 0) {
        _memset((void *)(*(int *)(param_1 + 0xf90) + *(int *)(param_1 + 0xf14)),0,
                *(uint *)(param_1 + 0xeb8) >> 1);
        _memset((void *)(*(int *)(param_1 + 0xf90) + *(int *)(param_1 + 0xf18)),0,
                *(size_t *)(param_1 + 0xeb8));
        _memset((void *)(*(int *)(param_1 + 0xf90) + *(int *)(param_1 + 0xf1c)),0,
                *(size_t *)(param_1 + 0xeb8));
        CWnd::GetDlgItem(param_1,0x3fa);
        FUN_005fe755();
        local_118 = 1;
        *(undefined4 *)(param_1 + 0xea8) = 0xff;
        CStringT<>();
        local_8._0_1_ = 0x2f;
        CStringT<>(&DAT_0066f7ec);
        local_8 = (uint)local_8._1_3_ << 8;
        FUN_00401d50(DAT_006d0d05);
        CStringT<>();
        local_8._0_1_ = 0x30;
        CStringT<>();
        local_8._0_1_ = 0x31;
        CStringT<>();
        local_8._0_1_ = 0x32;
        CStringT<>(&DAT_0066f82c);
        local_8 = (uint)local_8._1_3_ << 8;
        FUN_0040e090(DAT_006d0d05);
      }
      else {
        FUN_004f8e40();
        local_118 = FUN_00517430();
        iVar3 = FUN_00517430(&LAB_006c0810);
        local_118 = iVar3 + local_118;
        if (local_118 != 0) {
          CStringT<>();
          local_8._0_1_ = 0x33;
          CStringT<>(&DAT_0066f854);
          local_8 = (uint)local_8._1_3_ << 8;
          FUN_00401d50(DAT_006d0d05);
          CStringT<>();
          local_8._0_1_ = 0x34;
          CStringT<>();
          local_8._0_1_ = 0x35;
          CStringT<>();
          local_8._0_1_ = 0x36;
          CStringT<>(&DAT_0066f894);
          local_8 = (uint)local_8._1_3_ << 8;
          FUN_0040e090(DAT_006d0d05);
          CStringT<>();
          local_8._0_1_ = 0x37;
          CStringT<>();
          local_8._0_1_ = 0x38;
          CStringT<>();
          local_8._0_1_ = 0x39;
          CStringT<>(&DAT_0066f8f0);
          local_8 = (uint)local_8._1_3_ << 8;
          FUN_0040e090(DAT_006d0d05);
        }
      }
      break;
    case 0x260a:
      FUN_004dbcc0();
      break;
    case 0x260b:
      iVar3 = FUN_00401e00(&local_210,&local_110);
      if (iVar3 == 0) {
        local_8 = 0xffffffff;
        FUN_00401320();
        goto LAB_004f36e9;
      }
      local_118 = FUN_005103e0();
      FUN_00510a80();
      if (0 < local_118) {
        CWnd::GetDlgItem(param_1,0x3fa);
        FUN_005fe755();
        *(undefined4 *)(param_1 + 0xea8) = 0xff;
        CStringT<>();
        local_8._0_1_ = 0x14;
        CStringT<>(&DAT_0066f4a0);
        local_8 = (uint)local_8._1_3_ << 8;
        FUN_00401d50(DAT_006d0d05);
        CStringT<>();
        local_8._0_1_ = 0x15;
        CStringT<>();
        local_8._0_1_ = 0x16;
        CStringT<>();
        local_8._0_1_ = 0x17;
        CStringT<>(&DAT_0066f4e0);
        local_8 = (uint)local_8._1_3_ << 8;
        FUN_0040e090(DAT_006d0d05);
      }
      break;
    case 0x260c:
      iVar3 = FUN_00401e00(&local_210,&local_110);
      if (iVar3 == 0) {
        local_8 = 0xffffffff;
        FUN_00401320();
        goto LAB_004f36e9;
      }
      local_118 = FUN_005107f0();
      if (0 < local_118) {
        CWnd::GetDlgItem(param_1,0x3fa);
        FUN_005fe755();
        *(undefined4 *)(param_1 + 0xea8) = 0xff;
        CStringT<>();
        local_8._0_1_ = 0xc;
        CStringT<>(&DAT_0066f3c8);
        local_8 = (uint)local_8._1_3_ << 8;
        FUN_00401d50(DAT_006d0d05);
        CStringT<>();
        local_8._0_1_ = 0xd;
        CStringT<>();
        local_8._0_1_ = 0xe;
        CStringT<>();
        local_8._0_1_ = 0xf;
        CStringT<>(&DAT_0066f408);
        local_8 = (uint)local_8._1_3_ << 8;
        FUN_0040e090(DAT_006d0d05);
      }
      break;
    case 0x260d:
      FUN_00414940();
      cVar2 = FUN_00410c50();
      if (cVar2 == '\0') {
        local_8 = 0xffffffff;
        FUN_00401320();
        goto LAB_004f36e9;
      }
      local_118 = FUN_005107f0();
      if (0 < local_118) {
        CWnd::GetDlgItem(param_1,0x3fa);
        FUN_005fe755();
        *(undefined4 *)(param_1 + 0xea8) = 0xff;
        CStringT<>();
        local_8._0_1_ = 0x10;
        CStringT<>(&DAT_0066f434);
        local_8 = (uint)local_8._1_3_ << 8;
        FUN_00401d50(DAT_006d0d05);
        CStringT<>();
        local_8._0_1_ = 0x11;
        CStringT<>();
        local_8._0_1_ = 0x12;
        CStringT<>();
        local_8._0_1_ = 0x13;
        CStringT<>(&DAT_0066f474);
        local_8 = (uint)local_8._1_3_ << 8;
        FUN_0040e090(DAT_006d0d05);
      }
    }
  }
  if (local_118 == 0) {
    CStringT<>();
    local_8._0_1_ = 0x45;
    CStringT<>(&LAB_0066fae0);
    local_8 = (uint)local_8._1_3_ << 8;
    FUN_00401d50(DAT_006d0d05);
    CStringT<>();
    local_8._0_1_ = 0x46;
    CStringT<>();
    local_8._0_1_ = 0x47;
    CStringT<>();
    local_8._0_1_ = 0x48;
    CStringT<>(&LAB_0066fb58);
    local_8 = (uint)local_8._1_3_ << 8;
    FUN_0040e090(DAT_006d0d05);
  }
  FUN_0042ffc0();
  FUN_00414910();
  iVar3 = 0;
  this = CWnd::GetDlgItem(param_1,0x3f1);
  CWnd::EnableWindow(this,iVar3);
  cVar2 = FUN_00401b50();
  if (cVar2 == '\0') {
    local_8 = 0xffffffff;
    FUN_00401320();
  }
  else {
    CStringT<>();
    local_8._0_1_ = 0x49;
    CStringT<>();
    local_8._0_1_ = 0x4a;
    CStringT<>();
    local_8._0_1_ = 0x4b;
    CStringT<>(&DAT_0066fbb0);
    local_8 = (uint)local_8._1_3_ << 8;
    FUN_0040e090(DAT_006d0d05);
    local_8 = 0xffffffff;
    FUN_00401320();
  }
LAB_004f36e9:
  *unaff_FS_OFFSET = local_10;
  __security_check_cookie(local_18 ^ (uint)(local_10f + 0x10b));
  return;
}

