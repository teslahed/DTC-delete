
undefined4 __fastcall FUN_00432950(CDialog *param_1)

{
  uint uVar1;
  undefined4 uVar2;
  int iVar3;
  int *unaff_FS_OFFSET;
  __uint64 _Var4;
  undefined4 uVar5;
  undefined4 uVar6;
  undefined1 local_68 [4];
  void *local_64;
  CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_> local_60 [4];
  int local_5c;
  undefined1 local_54 [4];
  uint local_50;
  undefined1 local_48 [4];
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
  undefined4 local_8;
  
  local_8 = 0xffffffff;
  puStack_c = &LAB_0063b363;
  local_10 = *unaff_FS_OFFSET;
  uVar1 = DAT_006c34ec ^ (uint)(local_44 + 0x40);
  *unaff_FS_OFFSET = (int)&local_10;
  CDialog::OnInitDialog(param_1);
  CStringT<>(uVar1);
  local_8 = 0;
  CStringT<>();
  local_8._0_1_ = 1;
  CFile::CFile(local_44);
  local_8._0_1_ = 2;
  uVar6 = 0;
  uVar5 = 0;
  ATL::operator+(local_60,(char *)(param_1 + 0x78));
  local_8._0_1_ = 3;
  uVar2 = FUN_004015c0(uVar5,uVar6);
  local_5c = FUN_00601f46(uVar2,uVar5,uVar6);
  local_8 = CONCAT31(local_8._1_3_,2);
  FUN_00401320();
  if (local_5c == 0) {
    FUN_005fa377("Do not found file description.","ERROR",0x10);
  }
  else {
    CFile::SeekToBegin(local_44);
    _Var4 = CFile::GetLength(local_44);
    local_20 = (uint)_Var4;
    local_64 = operator_new(local_20);
    local_2c = local_64;
    FUN_00601898(local_64,local_20);
    FUN_00601b28();
  }
  local_34 = local_2c;
  CStringT<>(local_2c);
  local_8._0_1_ = 4;
  CStringT<>();
  local_8._0_1_ = 5;
  CStringT<>();
  local_8 = CONCAT31(local_8._1_3_,6);
  local_50 = FUN_00413630(*(undefined4 *)(param_1 + 0x88),*(undefined4 *)(param_1 + 0x90),
                          *(undefined4 *)(param_1 + 0x94),*(undefined4 *)(param_1 + 0x8c),
                          *(undefined4 *)(param_1 + 0x74),1);
  for (local_24 = 0; local_24 < local_50; local_24 = local_24 + 2) {
    if ((*(byte *)(*(int *)(param_1 + 0x88) + 1 + local_24) & 0xc0) == 0) {
      FUN_00401340(&DAT_00655174);
      FUN_00401340(&DAT_00655178);
    }
    else if ((*(byte *)(*(int *)(param_1 + 0x88) + 1 + local_24) & 0xc0) == 0x40) {
      FUN_00401340(&DAT_0065517c);
      FUN_00401340(&DAT_00655180);
    }
    else if ((*(byte *)(*(int *)(param_1 + 0x88) + 1 + local_24) & 0xc0) == 0x80) {
      FUN_00401340(&DAT_00655184);
      FUN_00401340(&DAT_00655188);
    }
    else if ((*(byte *)(*(int *)(param_1 + 0x88) + 1 + local_24) & 0xc0) == 0xc0) {
      FUN_00401340(&DAT_0065518c);
      FUN_00401340(&DAT_00655190);
    }
    FUN_004019a0(local_54,&DAT_00655194,*(ushort *)(*(int *)(param_1 + 0x88) + local_24) & 0x3fff);
    FUN_00413d70(local_54);
    FUN_00413d70(local_54);
    iVar3 = FUN_00413db0("97615000000052FC");
    if ((iVar3 == 0) || (iVar3 = FUN_00413db0("9761500000005215"), iVar3 == 0)) {
      FUN_004019a0(local_54,"(%04X)",*(undefined2 *)(*(int *)(param_1 + 0x8c) + local_24));
      FUN_00413d70(local_54);
      FUN_004019a0(local_54,"(%02X,",*(undefined1 *)(*(int *)(param_1 + 0x90) + (local_24 >> 1)));
      FUN_00413d70(local_54);
      FUN_004019a0(local_54,"%04X)",*(undefined2 *)(*(int *)(param_1 + 0x94) + local_24));
      FUN_00413d70(local_54);
    }
    uVar5 = 0;
    uVar2 = FUN_004015c0(0);
    local_14 = FUN_00413fc0(uVar2,uVar5);
    if (local_14 == -1) {
      FUN_00413d90(" - Description not found");
    }
    else {
      local_28 = FUN_00413fc0(&DAT_006551dc,local_14);
      if (local_28 != -1) {
        local_1c = local_14 + 6;
        uVar2 = FUN_00414040(local_68,local_1c,(local_28 - local_14) + -6);
        local_8._0_1_ = 7;
        FUN_004149e0(uVar2);
        local_8 = CONCAT31(local_8._1_3_,6);
        FUN_00401320();
        FUN_00413d90(&DAT_006551e0);
        FUN_00413d70(local_48);
      }
    }
    if (*(char *)(*(int *)(param_1 + 0x90) + (local_24 >> 1)) == '\0') {
      uVar6 = 0xff;
      uVar5 = 0;
      uVar2 = FUN_004015c0(0,0xff);
      FUN_004318a0(uVar2,uVar5,uVar6);
    }
    else {
      uVar6 = 0xc800;
      uVar5 = 0;
      uVar2 = FUN_004015c0(0,0xc800);
      FUN_004318a0(uVar2,uVar5,uVar6);
    }
  }
  local_18 = FUN_00431d40();
  FUN_004019a0(local_54,"Quantity DTC - %d",local_18);
  uVar2 = FUN_004015c0();
  CWnd::GetDlgItem((CWnd *)param_1,0x437);
  FUN_005fe755(uVar2);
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

