
void __thiscall FUN_0046dd50(CWnd *param_1,int param_2)

{
  CWnd *pCVar1;
  undefined4 uVar2;
  void *pvVar3;
  int *unaff_FS_OFFSET;
  int iVar4;
  int local_10;
  undefined1 *puStack_c;
  int local_8;
  
  local_8 = 0xffffffff;
  puStack_c = &LAB_0063e98d;
  local_10 = *unaff_FS_OFFSET;
  *unaff_FS_OFFSET = (int)&local_10;
  FUN_0044de50();
  if (param_2 != 0) {
    CStringT<>();
    local_8 = 0;
    iVar4 = 1;
    pCVar1 = CWnd::GetDlgItem(param_1,0x3ef);
    CWnd::EnableWindow(pCVar1,iVar4);
    iVar4 = 0;
    pCVar1 = CWnd::GetDlgItem(param_1,0x3f0);
    CWnd::EnableWindow(pCVar1,iVar4);
    iVar4 = 0;
    pCVar1 = CWnd::GetDlgItem(param_1,0x3f1);
    CWnd::EnableWindow(pCVar1,iVar4);
    iVar4 = 0;
    pCVar1 = CWnd::GetDlgItem(param_1,0x3ea);
    CWnd::EnableWindow(pCVar1,iVar4);
    if (*(int *)(param_1 + 0xf8) == 0) {
      (*DAT_006526e8)();
      CStringT<>();
      local_8._0_1_ = 1;
      (*DAT_006526e8)();
      CStringT<>();
      local_8 = (uint)local_8._1_3_ << 8;
      uVar2 = FUN_004099d0();
      *(undefined4 *)(param_1 + 0xf8) = uVar2;
      if (*(int *)(param_1 + 0xf8) != 0) {
        pvVar3 = operator_new(*(uint *)(param_1 + 0xf8));
        FUN_00408fa0();
        *(void **)(param_1 + 0x21c) = pvVar3;
      }
    }
    switch(*(undefined2 *)(param_1 + 0x22e)) {
    case 0x2101:
      FUN_00401340();
      FUN_00401340();
      FUN_00401340();
      iVar4 = 1;
      pCVar1 = CWnd::GetDlgItem(param_1,0x3ea);
      CWnd::EnableWindow(pCVar1,iVar4);
      break;
    case 0x2102:
      FUN_00401340();
      FUN_00401340();
      FUN_00401340();
      break;
    case 0x2103:
      FUN_00401340();
      FUN_00401340();
      FUN_00401340();
      break;
    case 0x2104:
      FUN_00401340();
      FUN_00401340();
      FUN_00401340();
      break;
    case 0x2106:
      FUN_00401340();
      FUN_00401340();
      FUN_00401340();
    }
    FUN_004015c0();
    CWnd::GetDlgItem(param_1,0x3f9);
    FUN_005fe755();
    if ((int)(uint)*(ushort *)(param_1 + 0x22e) >> 8 == 0x13) {
      iVar4 = 5;
      pCVar1 = CWnd::GetDlgItem(param_1,0x3fc);
      CWnd::ShowWindow(pCVar1,iVar4);
      iVar4 = 5;
      pCVar1 = CWnd::GetDlgItem(param_1,0x3fb);
      CWnd::ShowWindow(pCVar1,iVar4);
    }
    else {
      iVar4 = 0;
      pCVar1 = CWnd::GetDlgItem(param_1,0x3fc);
      CWnd::ShowWindow(pCVar1,iVar4);
      iVar4 = 0;
      pCVar1 = CWnd::GetDlgItem(param_1,0x3fb);
      CWnd::ShowWindow(pCVar1,iVar4);
    }
    FUN_004015c0();
    CWnd::GetDlgItem(param_1,0x3f1);
    FUN_005fe755();
    FUN_004015c0();
    CWnd::GetDlgItem(param_1,0x3ec);
    FUN_005fe755();
    *(undefined4 *)(param_1 + 0xbc) = 0;
    *(undefined4 *)(param_1 + 0xb8) = 0;
    *(undefined4 *)(param_1 + 0xc0) = 0;
    *(undefined4 *)(param_1 + 0xc4) = 0;
    *(undefined4 *)(param_1 + 200) = 0;
    CWnd::GetDlgItem(param_1,0x3fc);
    FUN_005fe755();
    CWnd::GetDlgItem(param_1,0x3fa);
    FUN_005fe755();
    CWnd::GetDlgItem(param_1,0x3f7);
    FUN_005fe755();
    CWnd::GetDlgItem(param_1,0x3fe);
    FUN_005fe755();
    CWnd::GetDlgItem(param_1,0x3f5);
    FUN_005fe755();
    CWnd::GetDlgItem(param_1,0x3f6);
    FUN_005fe755();
    param_1[0x250] = (CWnd)0x0;
    *(undefined4 *)(param_1 + 0x90) = 7;
    *(undefined4 *)(param_1 + 0x94) = 0;
    if (*(int *)(param_1 + 0x214) != 0) {
      CStringT<>();
      local_8._0_1_ = 2;
      CStringT<>();
      local_8._0_1_ = 3;
      CStringT<>();
      local_8._0_1_ = 4;
      CStringT<>(&DAT_00661c9c);
      local_8 = (uint)local_8._1_3_ << 8;
      uVar2 = FUN_0040e090(DAT_006d0d05);
      *(undefined4 *)(param_1 + 0x90) = uVar2;
      if (*(int *)(param_1 + 0x90) == 7) {
        FUN_0046e3e0();
      }
    }
    local_8 = 0xffffffff;
    FUN_00401320();
  }
  *unaff_FS_OFFSET = local_10;
  return;
}

