
/* WARNING: Removing unreachable block (ram,0x0045706a) */

void __fastcall FUN_00456c90(CWnd *param_1)

{
  char cVar1;
  int iVar2;
  CWnd *this;
  int *unaff_FS_OFFSET;
  undefined1 local_210;
  undefined1 local_20f;
  undefined2 local_20e;
  int local_118;
  undefined1 local_110;
  undefined1 local_10f [251];
  uint local_14;
  int local_10;
  undefined1 *puStack_c;
  undefined4 local_8;
  
  local_8 = 0xffffffff;
  puStack_c = &LAB_0063cf99;
  local_10 = *unaff_FS_OFFSET;
  local_14 = DAT_006c34ec ^ (uint)(local_10f + 0x10b);
  *unaff_FS_OFFSET = (int)&local_10;
  CStringT<>();
  local_8 = 0;
  local_110 = 0;
  _memset(local_10f,0,0xf1);
  local_210 = 0;
  _memset(&local_20f,0,0xf1);
  CWnd::UpdateData(param_1,1);
  local_20e = *(undefined2 *)(param_1 + 0x110);
  cVar1 = FUN_00401a80();
  if (cVar1 == '\0') {
    local_210 = 2;
    iVar2 = FUN_00401e00(&local_210,&local_110);
    if (iVar2 == 0) {
      local_8 = 0xffffffff;
      FUN_00401320();
    }
    else {
      iVar2 = FUN_00401e00(&local_210,&local_110);
      if (iVar2 == 0) {
        local_8 = 0xffffffff;
        FUN_00401320();
      }
      else {
        iVar2 = FUN_00401e00(&local_210,&local_110);
        if (iVar2 == 0) {
          local_8 = 0xffffffff;
          FUN_00401320();
        }
        else {
          local_118 = 0;
          if (*(int *)(param_1 + 0x110) == 0x1d01) {
            FUN_00459220();
            FUN_00459540();
          }
          else if (*(int *)(param_1 + 0x110) == 0x1d02) {
            FUN_00459220();
          }
          else if (*(int *)(param_1 + 0x110) == 0x1d03) {
            FUN_00459220();
          }
          else if (*(int *)(param_1 + 0x110) == 0x1d04) {
            FUN_00414940();
            cVar1 = FUN_00410c50();
            if (cVar1 == '\0') {
              local_8 = 0xffffffff;
              FUN_00401320();
              goto LAB_004573ff;
            }
            FUN_00459220();
          }
          if (local_118 == 0) {
            CStringT<>();
            local_8._0_1_ = 8;
            CStringT<>(&LAB_0065e574);
            local_8 = (uint)local_8._1_3_ << 8;
            FUN_00401d50(DAT_006d0d05);
            CStringT<>();
            local_8._0_1_ = 9;
            CStringT<>();
            local_8._0_1_ = 10;
            CStringT<>();
            local_8._0_1_ = 0xb;
            CStringT<>(&LAB_0065e5ec);
            local_8 = (uint)local_8._1_3_ << 8;
            FUN_0040e090(DAT_006d0d05);
          }
          FUN_0042ffc0();
          FUN_00414910();
          iVar2 = 0;
          this = CWnd::GetDlgItem(param_1,0x3f1);
          CWnd::EnableWindow(this,iVar2);
          cVar1 = FUN_00401b50();
          if (cVar1 == '\0') {
            local_8 = 0xffffffff;
            FUN_00401320();
          }
          else {
            CStringT<>();
            local_8._0_1_ = 0xc;
            CStringT<>();
            local_8._0_1_ = 0xd;
            CStringT<>();
            local_8._0_1_ = 0xe;
            CStringT<>(&DAT_0065e644);
            local_8 = (uint)local_8._1_3_ << 8;
            FUN_0040e090(DAT_006d0d05);
            local_8 = 0xffffffff;
            FUN_00401320();
          }
        }
      }
    }
  }
  else {
    CStringT<>();
    local_8._0_1_ = 1;
    CStringT<>();
    local_8._0_1_ = 2;
    CStringT<>();
    local_8._0_1_ = 3;
    CStringT<>(&DAT_0065e4a4);
    local_8 = (uint)local_8._1_3_ << 8;
    FUN_0040e090(DAT_006d0d05);
    local_8 = 0xffffffff;
    FUN_00401320();
  }
LAB_004573ff:
  *unaff_FS_OFFSET = local_10;
  __security_check_cookie(local_14 ^ (uint)(local_10f + 0x10b));
  return;
}

