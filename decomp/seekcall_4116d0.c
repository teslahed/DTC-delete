
void FUN_004116d0(undefined4 param_1,char param_2)

{
  int iVar1;
  undefined4 uVar2;
  CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_> *pCVar3;
  __uint64 _Var4;
  undefined4 uVar5;
  undefined4 uVar6;
  CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_> local_c4 [4];
  CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_> local_c0 [4];
  CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_> local_bc [4];
  CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_> local_b8 [4];
  CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_> local_b4 [4];
  CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_> local_b0 [4];
  CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_> local_ac [4];
  CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_> local_a8 [4];
  CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_> local_a4 [4];
  CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_> local_a0 [4];
  CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_> local_9c [24];
  CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_> local_84 [4];
  int local_80;
  undefined1 local_7c [4];
  undefined1 local_78 [4];
  undefined1 local_74 [4];
  undefined1 local_70 [4];
  undefined1 local_6c [4];
  undefined1 local_68 [12];
  CTime local_5c [8];
  undefined2 local_54;
  uint local_4c;
  undefined2 local_48;
  int local_44;
  undefined2 local_3c;
  CStdioFile local_38 [24];
  undefined2 local_20;
  void *local_1c;
  undefined2 local_18;
  int local_14;
  undefined2 local_10;
  CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_> local_c [8];
  
  CStdioFile::CStdioFile(local_38);
  CStringT<>();
  CStringT<>();
  CStringT<>();
  CStringT<>();
  CStringT<>();
  CStringT<>();
  CStringT<>();
  ATL::CTime::GetTickCount();
  iVar1 = ATL::CTime::GetYear(local_5c);
  local_10 = (undefined2)iVar1;
  iVar1 = ATL::CTime::GetMonth(local_5c);
  local_3c = (undefined2)iVar1;
  iVar1 = ATL::CTime::GetDay(local_5c);
  local_18 = (undefined2)iVar1;
  iVar1 = ATL::CTime::GetHour(local_5c);
  local_54 = (undefined2)iVar1;
  iVar1 = ATL::CTime::GetMinute(local_5c);
  local_20 = (undefined2)iVar1;
  iVar1 = ATL::CTime::GetSecond(local_5c);
  local_48 = (undefined2)iVar1;
  uVar2 = FUN_00413be0(local_68,&DAT_006535c4);
  FUN_004149e0(uVar2);
  FUN_00401320();
  uVar2 = FUN_00413be0(local_6c,&DAT_006535c8);
  FUN_004149e0(uVar2);
  FUN_00401320();
  uVar2 = FUN_00413be0(local_70,&DAT_006535cc);
  FUN_004149e0(uVar2);
  FUN_00401320();
  uVar2 = FUN_00413be0(local_74,&DAT_006535d0);
  FUN_004149e0(uVar2);
  FUN_00401320();
  uVar2 = FUN_00413be0(local_78,&DAT_006535d4);
  FUN_004149e0(uVar2);
  FUN_00401320();
  uVar2 = FUN_00413be0(local_7c,&DAT_006535d8);
  FUN_004149e0(uVar2);
  FUN_00401320();
  uVar6 = 0;
  uVar5 = 0x3001;
  ATL::operator+(local_84,&param_2);
  uVar2 = FUN_004015c0(uVar5,uVar6);
  local_80 = Open(uVar2,uVar5,uVar6);
  FUN_00401320();
  if (local_80 != 0) {
    _Var4 = CStdioFile::GetLength(local_38);
    local_44 = (int)_Var4;
    if (local_44 == 0) {
      CFile::SeekToBegin((CFile *)local_38);
    }
    else {
      CFile::SeekToEnd((CFile *)local_38);
    }
    CStringT<>(&DAT_006535e4);
    CStringT<>(&DAT_006535e8);
    CStringT<>(&DAT_006535ec);
    CStringT<>(&DAT_006535f0);
    CStringT<>(&DAT_006535f4);
    pCVar3 = (CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_> *)
             ATL::operator+(local_9c,local_c);
    pCVar3 = (CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_> *)
             ATL::operator+(local_a0,pCVar3);
    pCVar3 = (CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_> *)
             ATL::operator+(local_a4,pCVar3);
    pCVar3 = (CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_> *)
             ATL::operator+(local_a8,pCVar3);
    pCVar3 = (CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_> *)
             ATL::operator+(local_ac,pCVar3);
    pCVar3 = (CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_> *)
             ATL::operator+(local_b0,pCVar3);
    pCVar3 = (CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_> *)
             ATL::operator+(local_b4,pCVar3);
    pCVar3 = (CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_> *)
             ATL::operator+(local_b8,pCVar3);
    pCVar3 = (CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_> *)
             ATL::operator+(local_bc,pCVar3);
    pCVar3 = (CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_> *)
             ATL::operator+(local_c0,pCVar3);
    uVar2 = ATL::operator+(local_c4,pCVar3);
    FUN_004149e0(uVar2);
    FUN_00401320();
    FUN_00401320();
    FUN_00401320();
    FUN_00401320();
    FUN_00401320();
    FUN_00401320();
    FUN_00401320();
    FUN_00401320();
    FUN_00401320();
    FUN_00401320();
    FUN_00401320();
    FUN_00401320();
    FUN_00401320();
    FUN_00401320();
    FUN_00401320();
    FUN_00401320();
    local_4c = FUN_004015a0();
    local_1c = (void *)FUN_004015c0();
    for (local_14 = 0; local_14 < (int)local_4c; local_14 = local_14 + 1) {
      *(byte *)((int)local_1c + local_14) = *(byte *)((int)local_1c + local_14) ^ 0xaa;
    }
    CStdioFile::Write(local_38,local_1c,local_4c);
    CStdioFile::Close(local_38);
  }
  FUN_00401320();
  FUN_00401320();
  FUN_00401320();
  FUN_00401320();
  FUN_00401320();
  FUN_00401320();
  FUN_00401320();
  CStdioFile::~CStdioFile(local_38);
  FUN_00401320();
  FUN_00401320();
  return;
}

