
/* WARNING: Removing unreachable block (ram,0x0051394c) */
/* WARNING: Removing unreachable block (ram,0x005139cc) */
/* WARNING: Removing unreachable block (ram,0x005139c3) */
/* WARNING: Removing unreachable block (ram,0x00513a05) */
/* WARNING: Removing unreachable block (ram,0x00513a17) */
/* WARNING: Removing unreachable block (ram,0x00513a0e) */
/* WARNING: Removing unreachable block (ram,0x00513a52) */
/* WARNING: Removing unreachable block (ram,0x00513b0d) */
/* WARNING: Removing unreachable block (ram,0x00513b3f) */
/* WARNING: Removing unreachable block (ram,0x00513b2a) */
/* WARNING: Removing unreachable block (ram,0x00513b49) */

void __fastcall FUN_00512010(CWnd *param_1)

{
  ushort uVar1;
  char cVar2;
  CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_> *pCVar3;
  int iVar4;
  uint uVar5;
  CWnd *pCVar6;
  CWnd *pCVar7;
  int *unaff_FS_OFFSET;
  __uint64 _Var8;
  undefined1 auStackY_4d4 [128];
  undefined1 auStack_436 [2];
  CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_> local_278 [8];
  char local_270 [4];
  void *local_26c;
  undefined1 *local_268;
  undefined1 *local_264;
  undefined1 *local_260;
  undefined1 *local_25c;
  undefined1 *local_258;
  undefined1 *local_254;
  undefined1 *local_250;
  undefined1 *local_24c;
  void *local_248;
  CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_> local_244 [4];
  int local_240;
  CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_> local_23c [8];
  undefined1 *local_234;
  undefined1 *local_230;
  undefined1 *local_22c;
  undefined1 *local_228;
  undefined1 *local_224;
  undefined1 *local_220;
  undefined1 *local_21c;
  undefined1 *local_218;
  undefined1 *local_214;
  undefined1 *local_210;
  undefined1 *local_20c;
  undefined1 *local_208;
  undefined1 *local_204;
  undefined1 *local_200;
  undefined1 *local_1fc;
  undefined1 *local_1f8;
  undefined1 *local_1f4;
  undefined1 *local_1f0;
  undefined1 *local_1ec;
  undefined1 *local_1e8;
  undefined1 *local_1e4;
  undefined1 *local_1e0;
  undefined1 *local_1dc;
  undefined1 *local_1d8;
  void *local_1d4;
  uint local_1d0;
  int local_1cc;
  int local_1c8;
  int local_1c0;
  uint local_1b4;
  CWnd *local_11c;
  undefined4 local_108;
  undefined4 local_100;
  CFile local_74 [19];
  char local_61;
  int local_44;
  int local_40;
  uint local_3c;
  undefined1 local_38 [32];
  undefined1 *local_18;
  uint local_14;
  int local_10;
  undefined1 *puStack_c;
  int local_8;
  
  local_8 = 0xffffffff;
  puStack_c = &LAB_0064503e;
  local_10 = *unaff_FS_OFFSET;
  *unaff_FS_OFFSET = (int)&local_10;
  CStringT<>();
  local_8 = 0;
  CStringT<>();
  local_8._0_1_ = 1;
  FUN_00451e10();
  local_8._0_1_ = 2;
  CWnd::GetDlgItem(param_1,0x3fa);
  FUN_005fe755();
  *(undefined4 *)(param_1 + 0xea8) = 0;
  CWnd::GetDlgItem(param_1,0x3f7);
  FUN_005fe755();
  *(undefined4 *)(param_1 + 0xe9c) = 0;
  CWnd::GetDlgItem(param_1,0x3f5);
  FUN_005fe755();
  *(undefined4 *)(param_1 + 0xea0) = 0;
  CWnd::GetDlgItem(param_1,0x3f6);
  FUN_005fe755();
  *(undefined4 *)(param_1 + 0xea4) = 0;
  FUN_0042ffc0();
  FUN_00401340();
  Empty();
  Empty();
  Empty();
  if ((*(int *)(param_1 + 0xeb4) == 0x280000) || (*(int *)(param_1 + 0xeb4) == 0x180000)) {
    if (*(int *)(param_1 + 0xeb4) == 0x280000) {
      *(undefined4 *)(param_1 + 0xf8c) = 0x240000;
    }
    else {
      *(undefined4 *)(param_1 + 0xf8c) = 0x40000;
    }
    if ((*(int *)(*(int *)(param_1 + 0xeb4) + -4 + *(int *)(param_1 + 0xf90)) == 0x55aa55aa) ||
       (*(int *)(*(int *)(param_1 + 0xf8c) + 6 + *(int *)(param_1 + 0xf90)) == -0x55aa55ab)) {
      if (*(short *)(*(int *)(param_1 + 0xf90) + *(int *)(param_1 + 0xf8c)) == -0x55fe) {
        local_3c = *(int *)(param_1 + 0xeb4) - 0x10;
        while( true ) {
          if (local_3c <= *(int *)(param_1 + 0xf8c) - 0x100U) goto LAB_005127e8;
          if (((*(char *)(*(int *)(param_1 + 0xf90) + local_3c) == '/') &&
              (*(char *)(*(int *)(param_1 + 0xf90) + 1 + local_3c) == 'H')) &&
             (*(char *)(*(int *)(param_1 + 0xf90) + 9 + local_3c) == '/')) break;
          local_3c = local_3c - 1;
        }
        local_3c = local_3c + 1;
        for (local_1b4 = 0;
            (local_1b4 < 0x10 &&
            (*(char *)(*(int *)(param_1 + 0xf90) + local_3c + local_1b4) != '/'));
            local_1b4 = local_1b4 + 1) {
          FUN_004019a0();
          FUN_00413d70();
        }
        local_3c = local_3c + 9;
        for (local_1b4 = 0;
            (local_1b4 < 0x10 &&
            (*(char *)(*(int *)(param_1 + 0xf90) + local_3c + local_1b4) != '\0'));
            local_1b4 = local_1b4 + 1) {
          FUN_004019a0();
          FUN_00413d70();
        }
LAB_005127e8:
        cVar2 = FUN_00415cf0();
        if (cVar2 != '\0') {
          local_220 = auStackY_4d4 + 0x8c;
          CStringT<>();
          local_8._0_1_ = 0xf;
          local_224 = auStackY_4d4 + 0x88;
          CStringT<>();
          local_8._0_1_ = 2;
          FUN_00401d50();
          local_228 = auStack_436 + -10;
          CStringT<>();
          local_8._0_1_ = 0x10;
          local_22c = auStack_436 + -0xe;
          CStringT<>();
          local_8._0_1_ = 0x11;
          local_230 = auStackY_4d4 + 0x8c;
          CStringT<>();
          local_8._0_1_ = 0x12;
          local_234 = auStackY_4d4 + 0x88;
          CStringT<>();
          local_8._0_1_ = 2;
          FUN_0040e090();
        }
        FUN_00401340();
        FUN_004015c0();
        CWnd::GetDlgItem(param_1,0x3f7);
        FUN_005fe755();
        *(undefined4 *)(param_1 + 0xe9c) = 0xc800;
        pCVar3 = (CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_> *)
                 FUN_0046d3f0();
        local_8._0_1_ = 0x13;
        ATL::operator+(local_23c,pCVar3);
        local_8._0_1_ = 0x14;
        FUN_004149e0();
        local_8._0_1_ = 0x13;
        FUN_00401320();
        local_8 = CONCAT31(local_8._1_3_,2);
        FUN_00401320();
        local_1c0 = 0;
        local_14 = *(int *)(*(int *)(param_1 + 0xf8c) + 0x16 + *(int *)(param_1 + 0xf90)) + -0xe +
                   *(int *)(param_1 + 0xf8c);
        if (local_14 < *(uint *)(param_1 + 0xeb4)) {
          for (local_3c = *(int *)(param_1 + 0xf8c) + 0x40; local_3c < local_14;
              local_3c = local_3c + 1) {
            local_1c0 = (uint)*(byte *)(*(int *)(param_1 + 0xf90) + local_3c) + local_1c0;
          }
          if (*(int *)(*(int *)(param_1 + 0xf8c) + 2 + *(int *)(param_1 + 0xf90)) == local_1c0) {
            CWnd::GetDlgItem(param_1,0x3f6);
            FUN_005fe755();
            *(undefined4 *)(param_1 + 0xea4) = 0xc800;
          }
          else {
            CWnd::GetDlgItem(param_1,0x3f6);
            FUN_005fe755();
            *(undefined4 *)(param_1 + 0xea4) = 0xff;
          }
        }
        else {
          CWnd::GetDlgItem(param_1,0x3f6);
          FUN_005fe755();
          *(undefined4 *)(param_1 + 0xea4) = 0xff;
        }
        CFile::CFile(local_74);
        local_8._0_1_ = 0x15;
        local_18 = local_38;
        local_40 = 0;
        local_44 = 0;
        if (*(int *)(param_1 + 0xec8) != 0) {
          FUN_00413d90();
          local_40 = FUN_0050cdd0();
        }
        ATL::operator+(local_244,(char *)(param_1 + 0xe78));
        local_8._0_1_ = 0x16;
        FUN_004015c0();
        local_240 = FUN_00601f46();
        local_8 = CONCAT31(local_8._1_3_,0x15);
        FUN_00401320();
        if (local_240 != 0) {
          CFile::SeekToBegin(local_74);
          _Var8 = CFile::GetLength(local_74);
          *(int *)(param_1 + 0xec4) = (int)_Var8;
          local_248 = operator_new(*(uint *)(param_1 + 0xec4));
          *(void **)(param_1 + 0xf98) = local_248;
          FUN_00601898();
          FUN_00601b28();
          FUN_00413d90();
          local_44 = FUN_0050cdd0();
        }
        FUN_004015c0();
        CWnd::GetDlgItem(param_1,0x3f5);
        FUN_005fe755();
        *(undefined4 *)(param_1 + 0xea0) = 0xc800;
        local_61 = '\0';
        (*DAT_006526e8)();
        iVar4 = FUN_00413db0();
        if (iVar4 == 0) {
LAB_00512d74:
          if ((local_40 == 0) && (local_44 == 0)) {
            local_61 = '\x01';
          }
          else {
            local_24c = auStack_436 + -0xe;
            CStringT<>();
            local_8._0_1_ = 0x17;
            local_250 = auStackY_4d4 + 0x8c;
            CStringT<>();
            local_8._0_1_ = 0x18;
            local_254 = auStackY_4d4 + 0x88;
            CStringT<>();
            local_8._0_1_ = 0x19;
            local_258 = auStackY_4d4 + 0x84;
            CStringT<>(&DAT_00674590);
            local_8 = CONCAT31(local_8._1_3_,0x15);
            iVar4 = FUN_0040e090(DAT_006d0d05);
            if (iVar4 == 6) {
              local_61 = '\x01';
            }
          }
          if (local_61 != '\0') {
            if (*(int *)(*(int *)(param_1 + 0xf8c) + -4 + *(int *)(param_1 + 0xf90)) == 0x55aa55aa)
            {
              local_14 = 0;
              for (local_3c = 0; local_3c < *(int *)(param_1 + 0xeb4) - 100U;
                  local_3c = local_3c + 2) {
                if (((((*(char *)(*(int *)(param_1 + 0xf90) + local_3c) == -0x6f) &&
                      ((*(byte *)(*(int *)(param_1 + 0xf90) + 3 + local_3c) & 0xf) == 10)) &&
                     (*(char *)(*(int *)(param_1 + 0xf90) + 4 + local_3c) == -0x27)) &&
                    ((*(byte *)(*(int *)(param_1 + 0xf90) + 3 + local_3c) & 0xf0) ==
                     (*(byte *)(*(int *)(param_1 + 0xf90) + 5 + local_3c) & 0xf0))) ||
                   (((*(char *)(*(int *)(param_1 + 0xf90) + local_3c) == -0x6f &&
                     ((*(byte *)(*(int *)(param_1 + 0xf90) + 3 + local_3c) & 0xf) == 10)) &&
                    ((*(char *)(*(int *)(param_1 + 0xf90) + 8 + local_3c) == -0x27 &&
                     ((*(byte *)(*(int *)(param_1 + 0xf90) + 3 + local_3c) & 0xf0) ==
                      (*(byte *)(*(int *)(param_1 + 0xf90) + 9 + local_3c) & 0xf0))))))) {
                  local_14 = local_14 + 1;
                }
              }
              local_26c = operator_new(-(uint)((int)((ulonglong)local_14 * 4 >> 0x20) != 0) |
                                       (uint)((ulonglong)local_14 * 4));
              local_1c8 = 0;
              if (*(int *)(param_1 + 0xeb4) == 0x180000) {
                *(int *)(param_1 + 0xf8c) = *(int *)(param_1 + 0xf8c) + -0x20000;
              }
              for (local_3c = 0; local_3c < *(int *)(param_1 + 0xeb4) - 100U;
                  local_3c = local_3c + 2) {
                if (((*(char *)(*(int *)(param_1 + 0xf90) + local_3c) == -0x6f) &&
                    ((*(byte *)(*(int *)(param_1 + 0xf90) + 3 + local_3c) & 0xf) == 10)) &&
                   ((*(char *)(*(int *)(param_1 + 0xf90) + 4 + local_3c) == -0x27 &&
                    ((*(byte *)(*(int *)(param_1 + 0xf90) + 3 + local_3c) & 0xf0) ==
                     (*(byte *)(*(int *)(param_1 + 0xf90) + 5 + local_3c) & 0xf0))))) {
                  local_1cc = (*(uint *)(*(int *)(param_1 + 0xf90) + local_3c) & 0xfff000) * 0x10;
                  uVar1 = *(ushort *)(*(int *)(param_1 + 0xf90) + 6 + local_3c);
                  uVar5 = (uVar1 & 0xfc0) << 4;
                  local_1d0 = uVar5 | uVar1 & 0x3f | uVar1 >> 6 & 0x3c0;
                  if ((uVar5 & 0x8000) != 0) {
                    local_1d0 = local_1d0 | 0xffff0000;
                  }
                  local_1d0 = local_1cc + local_1d0;
                  if ((local_1d0 < *(int *)(param_1 + 0xf8c) + 0x20000U) &&
                     (*(uint *)(param_1 + 0xf8c) <= local_1d0)) {
                    *(uint *)((int)local_26c + local_1c8 * 4) = local_1d0;
                    local_1c8 = local_1c8 + 1;
                  }
                  local_3c = local_3c + 6;
                }
                else if ((((*(char *)(*(int *)(param_1 + 0xf90) + local_3c) == -0x6f) &&
                          ((*(byte *)(*(int *)(param_1 + 0xf90) + 3 + local_3c) & 0xf) == 10)) &&
                         (*(char *)(*(int *)(param_1 + 0xf90) + 8 + local_3c) == -0x27)) &&
                        ((*(byte *)(*(int *)(param_1 + 0xf90) + 3 + local_3c) & 0xf0) ==
                         (*(byte *)(*(int *)(param_1 + 0xf90) + 9 + local_3c) & 0xf0))) {
                  local_1cc = (*(uint *)(*(int *)(param_1 + 0xf90) + local_3c) & 0xfff000) * 0x10;
                  uVar1 = *(ushort *)(*(int *)(param_1 + 0xf90) + 10 + local_3c);
                  uVar5 = (uVar1 & 0xfc0) << 4;
                  local_1d0 = uVar5 | uVar1 & 0x3f | uVar1 >> 6 & 0x3c0;
                  if ((uVar5 & 0x8000) != 0) {
                    local_1d0 = local_1d0 | 0xffff0000;
                  }
                  local_1d0 = local_1cc + local_1d0;
                  if ((local_1d0 < *(int *)(param_1 + 0xf8c) + 0x20000U) &&
                     (*(uint *)(param_1 + 0xf8c) <= local_1d0)) {
                    *(uint *)((int)local_26c + local_1c8 * 4) = local_1d0;
                    local_1c8 = local_1c8 + 1;
                  }
                  local_3c = local_3c + 10;
                }
              }
              local_1d4 = local_26c;
              local_1c8 = FUN_00511ec0();
              *(void **)(param_1 + 0xc9c) = local_1d4;
              *(int *)(param_1 + 0xca0) = local_1c8;
              FUN_005154c0();
              FUN_004149e0();
              local_108 = *(undefined4 *)(param_1 + 0xf90);
              local_100 = *(undefined4 *)(param_1 + 0xeb4);
              FUN_004149e0();
              local_11c = param_1 + 0xbcc;
              ATL::operator+(local_270,
                             (CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_>
                              *)"KOREA;");
              local_8._0_1_ = 0x1d;
              pCVar3 = (CStringT<char,class_StrTraitMFC<char,class_ATL::ChTraitsCRT<char>_>_> *)
                       FUN_0046d3f0();
              local_8._0_1_ = 0x1e;
              ATL::operator+(local_278,pCVar3);
              local_8._0_1_ = 0x1f;
              FUN_0046d3f0();
              local_8._0_1_ = 0x20;
              FUN_004149e0();
              local_8._0_1_ = 0x1f;
              FUN_00401320();
              local_8._0_1_ = 0x1e;
              FUN_00401320();
              local_8._0_1_ = 0x1d;
              FUN_00401320();
              local_8 = CONCAT31(local_8._1_3_,0x15);
              FUN_00401320();
              FUN_005f8a79();
            }
            else {
              local_25c = auStack_436 + -0xe;
              CStringT<>();
              local_8._0_1_ = 0x1a;
              local_260 = auStackY_4d4 + 0x8c;
              CStringT<>();
              local_8._0_1_ = 0x1b;
              local_264 = auStackY_4d4 + 0x88;
              CStringT<>();
              local_8._0_1_ = 0x1c;
              local_268 = auStackY_4d4 + 0x84;
              CStringT<>(&DAT_006745f8);
              local_8 = CONCAT31(local_8._1_3_,0x15);
              FUN_0040e090(DAT_006d0d05);
            }
          }
        }
        else {
          (*DAT_006526e8)();
          iVar4 = FUN_00413db0();
          if (iVar4 == 0) goto LAB_00512d74;
        }
        if ((local_61 == '\0') && (local_40 != 0)) {
          pCVar6 = param_1 + 0xca4;
          pCVar7 = param_1 + 0xbcc;
          for (iVar4 = 0x36; iVar4 != 0; iVar4 = iVar4 + -1) {
            *(undefined4 *)pCVar7 = *(undefined4 *)pCVar6;
            pCVar6 = pCVar6 + 4;
            pCVar7 = pCVar7 + 4;
          }
        }
        else if ((local_61 == '\0') && (local_44 != 0)) {
          pCVar6 = param_1 + 0xd7c;
          pCVar7 = param_1 + 0xbcc;
          for (iVar4 = 0x36; iVar4 != 0; iVar4 = iVar4 + -1) {
            *(undefined4 *)pCVar7 = *(undefined4 *)pCVar6;
            pCVar6 = pCVar6 + 4;
            pCVar7 = pCVar7 + 4;
          }
        }
        if (*(int *)(param_1 + 0xc94) == 0) {
          CWnd::GetDlgItem(param_1,0x3fa);
          FUN_005fe755();
          *(undefined4 *)(param_1 + 0xea8) = 0;
          CWnd::GetDlgItem(param_1,0x3f6);
          FUN_005fe755();
          *(undefined4 *)(param_1 + 0xea4) = 0xff;
          CStringT<>();
          local_8._0_1_ = 0x22;
          CStringT<>(&DAT_0067469c);
          local_8._0_1_ = 0x15;
          FUN_00401d50(DAT_006d0d05);
          CStringT<>();
          local_8._0_1_ = 0x23;
          CStringT<>();
          local_8._0_1_ = 0x24;
          CStringT<>();
          local_8._0_1_ = 0x25;
          CStringT<>(&DAT_00674728);
          local_8 = CONCAT31(local_8._1_3_,0x15);
          FUN_0040e090(DAT_006d0d05);
        }
        else {
          CWnd::GetDlgItem(param_1,0x3fa);
          FUN_005fe755();
          *(undefined4 *)(param_1 + 0xea8) = 0xc800;
          CStringT<>();
          local_8._0_1_ = 0x21;
          CStringT<>(&DAT_00674648);
          local_8 = CONCAT31(local_8._1_3_,0x15);
          FUN_00401d50(DAT_006d0d05);
          iVar4 = 1;
          pCVar6 = CWnd::GetDlgItem(param_1,0x3f0);
          CWnd::EnableWindow(pCVar6,iVar4);
          iVar4 = 1;
          pCVar6 = CWnd::GetDlgItem(param_1,0x3f1);
          CWnd::EnableWindow(pCVar6,iVar4);
        }
        FUN_0042ffc0();
        local_8._0_1_ = 2;
        CFile::~CFile(local_74);
        local_8._0_1_ = 1;
        FUN_00452ef0();
        local_8 = (uint)local_8._1_3_ << 8;
        FUN_00401320();
        local_8 = 0xffffffff;
        FUN_00401320();
        goto LAB_00513c28;
      }
      local_208 = auStackY_4d4 + 0x8c;
      CStringT<>();
      local_8._0_1_ = 0xb;
      local_20c = auStackY_4d4 + 0x88;
      CStringT<>();
      local_8._0_1_ = 2;
      FUN_00401d50();
      local_210 = auStack_436 + -10;
      CStringT<>();
      local_8._0_1_ = 0xc;
      local_214 = auStack_436 + -0xe;
      CStringT<>();
      local_8._0_1_ = 0xd;
      local_218 = auStackY_4d4 + 0x8c;
      CStringT<>();
      local_8._0_1_ = 0xe;
      local_21c = auStackY_4d4 + 0x88;
      CStringT<>();
      local_8._0_1_ = 2;
      FUN_0040e090();
      local_8._0_1_ = 1;
      FUN_00452ef0();
      local_8 = (uint)local_8._1_3_ << 8;
      FUN_00401320();
      local_8 = 0xffffffff;
      FUN_00401320();
    }
    else {
      local_1f0 = auStackY_4d4 + 0x8c;
      CStringT<>();
      local_8._0_1_ = 7;
      local_1f4 = auStackY_4d4 + 0x88;
      CStringT<>();
      local_8._0_1_ = 2;
      FUN_00401d50();
      local_1f8 = auStack_436 + -10;
      CStringT<>();
      local_8._0_1_ = 8;
      local_1fc = auStack_436 + -0xe;
      CStringT<>();
      local_8._0_1_ = 9;
      local_200 = auStackY_4d4 + 0x8c;
      CStringT<>();
      local_8._0_1_ = 10;
      local_204 = auStackY_4d4 + 0x88;
      CStringT<>();
      local_8._0_1_ = 2;
      FUN_0040e090();
      local_8._0_1_ = 1;
      FUN_00452ef0();
      local_8 = (uint)local_8._1_3_ << 8;
      FUN_00401320();
      local_8 = 0xffffffff;
      FUN_00401320();
    }
  }
  else {
    local_1d8 = auStackY_4d4 + 0x8c;
    CStringT<>();
    local_8._0_1_ = 3;
    local_1dc = auStackY_4d4 + 0x88;
    CStringT<>();
    local_8._0_1_ = 2;
    FUN_00401d50();
    local_1e0 = auStack_436 + -10;
    CStringT<>();
    local_8._0_1_ = 4;
    local_1e4 = auStack_436 + -0xe;
    CStringT<>();
    local_8._0_1_ = 5;
    local_1e8 = auStackY_4d4 + 0x8c;
    CStringT<>();
    local_8._0_1_ = 6;
    local_1ec = auStackY_4d4 + 0x88;
    CStringT<>();
    local_8._0_1_ = 2;
    FUN_0040e090();
    local_8._0_1_ = 1;
    FUN_00452ef0();
    local_8 = (uint)local_8._1_3_ << 8;
    FUN_00401320();
    local_8 = 0xffffffff;
    FUN_00401320();
  }
LAB_00513c28:
  *unaff_FS_OFFSET = local_10;
  return;
}

