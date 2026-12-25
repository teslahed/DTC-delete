
/* WARNING: Function: __security_check_cookie replaced with injection: security_check_cookie */
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void __fastcall FUN_00455d80(CWnd *param_1)

{
  char cVar1;
  char *pcVar2;
  int iVar3;
  CWnd *pCVar4;
  int *unaff_FS_OFFSET;
  __uint64 _Var5;
  char acStackY_394 [128];
  char acStack_2f2 [26];
  uint local_2d8;
  CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_> local_25c [4];
  CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_> local_258 [4];
  int local_254;
  void *local_250;
  undefined1 *local_24c;
  undefined1 *local_248;
  undefined1 *local_244;
  undefined1 *local_240;
  void *local_230;
  char *local_22c;
  CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_> local_228 [4];
  int local_224;
  int local_220;
  CFile local_21c [16];
  uint local_20c;
  char *local_204;
  CFileDialog local_200 [460];
  uint local_34;
  CStringT<char,StrTraitMFC<char,ATL::ChTraitsCRT<char>_>_> local_30 [4];
  void *local_2c;
  CStdioFile local_28 [20];
  CStringT<char,StrTraitMFC<char,ATL::ChTraitsCRT<char>_>_> local_14 [4];
  int local_10;
  undefined1 *puStack_c;
  undefined4 local_8;
  
  local_8 = 0xffffffff;
  puStack_c = &LAB_0063ce4c;
  local_10 = *unaff_FS_OFFSET;
  local_34 = DAT_006c34ec ^ (uint)(local_14 + 0x10);
  *unaff_FS_OFFSET = (int)&local_10;
  CStringT<>();
  local_8 = 0;
  CFileDialog::CFileDialog(local_200,1,(char *)0x0,(char *)0x0,6,(char *)0x0,(CWnd *)0x0,0);
  local_8._0_1_ = 1;
  CStdioFile::CStdioFile(local_28);
  local_8._0_1_ = 2;
  CStringT<>();
  local_8._0_1_ = 3;
  ATL::operator+(local_228,(char *)(param_1 + 0x84));
  local_8._0_1_ = 4;
  FUN_004015c0();
  local_224 = Open();
  local_8 = CONCAT31(local_8._1_3_,3);
  FUN_00401320();
  if (local_224 != 0) {
    CStdioFile::ReadString(local_28,local_14);
    local_22c = operator_new(0x104);
    local_204 = local_22c;
    pcVar2 = (char *)FUN_004015c0();
    _strcpy(local_204,pcVar2);
    iVar3 = FUN_004015a0();
    if (iVar3 != 0) {
      iVar3 = FUN_0060901e();
      *(char **)(iVar3 + 0x1c) = local_204;
      iVar3 = FUN_0060901e();
      *(undefined4 *)(iVar3 + 0x20) = 0x104;
    }
    CStdioFile::Close(local_28);
  }
  local_230 = operator_new(0x104);
  local_2c = local_230;
  iVar3 = FUN_0060901e();
  *(void **)(iVar3 + 0x24) = local_2c;
  iVar3 = FUN_0060901e();
  *(undefined4 *)(iVar3 + 0x28) = 0x104;
  iVar3 = FUN_0060901e();
  *(char **)(iVar3 + 0xc) = "File firmware (*.*)";
  iVar3 = FUN_0060901e();
  *(char **)(iVar3 + 0x30) = "OPEN FILE";
  iVar3 = FUN_0060901e();
  *(uint *)(iVar3 + 0x34) = *(uint *)(iVar3 + 0x34) | 0x800000;
  *(undefined4 *)(param_1 + 0xd0) = 0;
  Empty();
  if (((*(int *)(param_1 + 0x130) == 7) && (*(int *)(param_1 + 0xf8) != 0)) &&
     (*(int *)(param_1 + 0x134) == 0)) {
    FUN_00401340();
    FUN_00413d70();
    FUN_00413d90();
    FUN_00413d70();
    FUN_00413d90();
    FUN_00413d70();
    FUN_00413d90();
    FUN_00413d70();
  }
  else {
    if (param_1[0x138] == (CWnd)0x0) {
      iVar3 = CFileDialog::DoModal(local_200);
      if (iVar3 == 2) {
        local_8._0_1_ = 2;
        FUN_00401320();
        local_8._0_1_ = 1;
        CStdioFile::~CStdioFile(local_28);
        local_8 = (uint)local_8._1_3_ << 8;
        CFileDialog::~CFileDialog(local_200);
        local_8 = 0xffffffff;
        FUN_00401320();
        goto LAB_004568c4;
      }
      GetPathName();
      local_8._0_1_ = 5;
      FUN_004149e0();
      local_8._0_1_ = 3;
      FUN_00401320();
      GetFileName();
      local_8._0_1_ = 6;
      FUN_004149e0();
      local_8._0_1_ = 3;
      FUN_00401320();
      cVar1 = FUN_00451d50();
      if (cVar1 != '\0') {
        local_8._0_1_ = 2;
        FUN_00401320();
        local_8._0_1_ = 1;
        CStdioFile::~CStdioFile(local_28);
        local_8 = (uint)local_8._1_3_ << 8;
        CFileDialog::~CFileDialog(local_200);
        local_8 = 0xffffffff;
        FUN_00401320();
        goto LAB_004568c4;
      }
      FUN_00401340();
      FUN_00413d70();
      FUN_004149e0();
      FUN_00413d90();
      GetFileTitle();
      local_8._0_1_ = 7;
      FUN_004149e0();
      local_8 = CONCAT31(local_8._1_3_,3);
      FUN_00401320();
      iVar3 = FUN_00413fc0();
      if (iVar3 == 0) {
        ATL::CStringT<char,StrTraitMFC<char,ATL::ChTraitsCRT<char>_>_>::Delete(local_30,0,7);
      }
      FUN_00413d70();
      FUN_004149e0();
    }
    FUN_004015c0();
    CFile();
    local_8._0_1_ = 8;
    local_240 = acStackY_394 + 0x90;
    ATL::operator+(acStackY_394 + 0x90,
                   (CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_> *)
                   "\r\nModule - ");
    local_8._0_1_ = 9;
    local_244 = acStackY_394 + 0x8c;
    ATL::operator+(acStackY_394 + 0x8c,
                   (CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_> *)
                   &DAT_0065e330);
    local_8._0_1_ = 8;
    FUN_00401d50(DAT_006d0d05);
    local_248 = acStackY_394 + 0x90;
    ATL::operator+(acStackY_394 + 0x90,
                   (CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_> *)
                   "\r\nFile: ");
    local_8._0_1_ = 10;
    local_24c = acStackY_394 + 0x8c;
    ATL::operator+(acStackY_394 + 0x8c,
                   (CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_> *)
                   &DAT_0065e348);
    local_8._0_1_ = 8;
    FUN_00401d50(DAT_006d0d05);
    _Var5 = CFile::GetLength(local_21c);
    *(int *)(param_1 + 0xb8) = (int)_Var5;
    local_250 = operator_new(*(uint *)(param_1 + 0xb8));
    *(void **)(param_1 + 0xf8) = local_250;
    FUN_00601898();
    FUN_00601b28();
    CStringT<>();
    local_8._0_1_ = 0xb;
    ATL::operator+(local_258,(char *)(param_1 + 0x84));
    local_8._0_1_ = 0xc;
    FUN_004015c0();
    local_254 = Open();
    local_8._0_1_ = 0xb;
    FUN_00401320();
    if (local_254 != 0) {
      CStdioFile::Close(local_28);
      FUN_004149e0();
      ATL::operator+(local_25c,(char *)(param_1 + 0x84));
      local_8._0_1_ = 0xd;
      FUN_004015c0();
      Open();
      local_8._0_1_ = 0xb;
      FUN_00401320();
      CFile::SeekToBegin((CFile *)local_28);
      pcVar2 = (char *)FUN_004015c0();
      CStdioFile::WriteString(local_28,pcVar2);
      CStdioFile::WriteString(local_28,"\n");
      CStdioFile::Close(local_28);
    }
    local_2d8 = (uint)(longlong)ROUND((double)*(uint *)(param_1 + 0xb8) * _DAT_0065ecf0);
    local_20c = local_2d8;
    DAT_006d0d00 = operator_new(local_2d8);
    (*DAT_006526e8)();
    iVar3 = FUN_00413db0();
    if (iVar3 != 0) {
      local_220 = FUN_00635660();
      if (local_220 == 0) {
        FUN_00414940();
        FUN_00408bd0();
        _free(DAT_006d0d00);
      }
    }
    FUN_004019a0();
    ATL::operator+(acStackY_394 + 0x90,
                   (CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_> *)
                   "\r\nFirmware Size: ");
    local_8._0_1_ = 0xe;
    ATL::operator+(acStackY_394 + 0x8c,
                   (CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_> *)
                   &DAT_0065e3b4);
    local_8._0_1_ = 0xb;
    FUN_00401d50(DAT_006d0d05);
    local_8._0_1_ = 8;
    FUN_00401320();
    local_8 = CONCAT31(local_8._1_3_,3);
    CFile::~CFile(local_21c);
  }
  *(undefined4 *)(param_1 + 0x134) = 1;
  iVar3 = 0;
  pCVar4 = CWnd::GetDlgItem(param_1,0x3f0);
  CWnd::EnableWindow(pCVar4,iVar3);
  iVar3 = 0;
  pCVar4 = CWnd::GetDlgItem(param_1,0x3f1);
  CWnd::EnableWindow(pCVar4,iVar3);
  FUN_004148e0();
  if (((*(int *)(param_1 + 0x110) == 0x1d01) || (*(int *)(param_1 + 0x110) == 0x1d02)) ||
     ((*(int *)(param_1 + 0x110) == 0x1d03 || (*(int *)(param_1 + 0x110) == 0x1d04)))) {
    FUN_00457c40();
  }
  local_8._0_1_ = 2;
  FUN_00401320();
  local_8._0_1_ = 1;
  CStdioFile::~CStdioFile(local_28);
  local_8 = (uint)local_8._1_3_ << 8;
  CFileDialog::~CFileDialog(local_200);
  local_8 = 0xffffffff;
  FUN_00401320();
LAB_004568c4:
  *unaff_FS_OFFSET = local_10;
  return;
}

