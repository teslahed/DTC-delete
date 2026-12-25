
/tmp/opencode/mega2.bin:     file format binary


Disassembly of section .data:

0000000000483c26 <.data>:
  483c26:	27                   	(bad)
  483c27:	66 00 8b 8d 5c f4 ff 	data16 add %cl,-0xba373(%rbx)
  483c2e:	ff 81 c1 80 00 00    	incl   0x80c1(%rcx)
  483c34:	00 e8                	add    %ch,%al
  483c36:	76 01                	jbe    0x483c39
  483c38:	f9                   	stc
  483c39:	ff 85 c0 75 30 8b    	incl   -0x74cf8a40(%rbp)
  483c3f:	85 5c f4 ff          	test   %ebx,-0x1(%rsp,%rsi,8)
  483c43:	ff 8b 88 d0 00 00    	decl   0xd088(%rbx)
  483c49:	00 51 8b             	add    %dl,-0x75(%rcx)
  483c4c:	95                   	xchg   %eax,%ebp
  483c4d:	5c                   	pop    %rsp
  483c4e:	f4                   	hlt
  483c4f:	ff                   	(bad)
  483c50:	ff 8b 82 14 02 00    	decl   0x21482(%rbx)
  483c56:	00 50 8b             	add    %dl,-0x75(%rax)
  483c59:	8d 5c f4 ff          	lea    -0x1(%rsp,%rsi,8),%ebx
  483c5d:	ff                   	ljmp   (bad)
  483c5e:	e8 5d 7d ff ff       	call   0x47b9c0
  483c63:	88 85 87 f5 ff ff    	mov    %al,-0xa79(%rbp)
  483c69:	e9 ef 04 00 00       	jmp    0x48415d
  483c6e:	68 20 27 66 00       	push   $0x662720
  483c73:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  483c79:	81 c1 80 00 00 00    	add    $0x80,%ecx
  483c7f:	e8 2c 01 f9 ff       	call   0x413db0
  483c84:	85 c0                	test   %eax,%eax
  483c86:	75 30                	jne    0x483cb8
  483c88:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  483c8e:	8b 91 d0 00 00 00    	mov    0xd0(%rcx),%edx
  483c94:	52                   	push   %rdx
  483c95:	8b 85 5c f4 ff ff    	mov    -0xba4(%rbp),%eax
  483c9b:	8b 88 14 02 00 00    	mov    0x214(%rax),%ecx
  483ca1:	51                   	push   %rcx
  483ca2:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  483ca8:	e8 e3 7d ff ff       	call   0x47ba90
  483cad:	88 85 87 f5 ff ff    	mov    %al,-0xa79(%rbp)
  483cb3:	e9 a5 04 00 00       	jmp    0x48415d
  483cb8:	68 2c 27 66 00       	push   $0x66272c
  483cbd:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  483cc3:	81 c1 80 00 00 00    	add    $0x80,%ecx
  483cc9:	e8 e2 00 f9 ff       	call   0x413db0
  483cce:	85 c0                	test   %eax,%eax
  483cd0:	75 30                	jne    0x483d02
  483cd2:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  483cd8:	8b 82 d0 00 00 00    	mov    0xd0(%rdx),%eax
  483cde:	50                   	push   %rax
  483cdf:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  483ce5:	8b 91 14 02 00 00    	mov    0x214(%rcx),%edx
  483ceb:	52                   	push   %rdx
  483cec:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  483cf2:	e8 a9 87 ff ff       	call   0x47c4a0
  483cf7:	88 85 87 f5 ff ff    	mov    %al,-0xa79(%rbp)
  483cfd:	e9 5b 04 00 00       	jmp    0x48415d
  483d02:	68 3c 27 66 00       	push   $0x66273c
  483d07:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  483d0d:	81 c1 80 00 00 00    	add    $0x80,%ecx
  483d13:	e8 98 00 f9 ff       	call   0x413db0
  483d18:	85 c0                	test   %eax,%eax
  483d1a:	75 30                	jne    0x483d4c
  483d1c:	8b 85 5c f4 ff ff    	mov    -0xba4(%rbp),%eax
  483d22:	8b 88 d0 00 00 00    	mov    0xd0(%rax),%ecx
  483d28:	51                   	push   %rcx
  483d29:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  483d2f:	8b 82 14 02 00 00    	mov    0x214(%rdx),%eax
  483d35:	50                   	push   %rax
  483d36:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  483d3c:	e8 8f 89 ff ff       	call   0x47c6d0
  483d41:	88 85 87 f5 ff ff    	mov    %al,-0xa79(%rbp)
  483d47:	e9 11 04 00 00       	jmp    0x48415d
  483d4c:	68 4c 27 66 00       	push   $0x66274c
  483d51:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  483d57:	81 c1 80 00 00 00    	add    $0x80,%ecx
  483d5d:	e8 4e 00 f9 ff       	call   0x413db0
  483d62:	85 c0                	test   %eax,%eax
  483d64:	75 30                	jne    0x483d96
  483d66:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  483d6c:	8b 91 d0 00 00 00    	mov    0xd0(%rcx),%edx
  483d72:	52                   	push   %rdx
  483d73:	8b 85 5c f4 ff ff    	mov    -0xba4(%rbp),%eax
  483d79:	8b 88 14 02 00 00    	mov    0x214(%rax),%ecx
  483d7f:	51                   	push   %rcx
  483d80:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  483d86:	e8 e5 91 ff ff       	call   0x47cf70
  483d8b:	88 85 87 f5 ff ff    	mov    %al,-0xa79(%rbp)
  483d91:	e9 c7 03 00 00       	jmp    0x48415d
  483d96:	68 58 27 66 00       	push   $0x662758
  483d9b:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  483da1:	81 c1 80 00 00 00    	add    $0x80,%ecx
  483da7:	e8 04 00 f9 ff       	call   0x413db0
  483dac:	85 c0                	test   %eax,%eax
  483dae:	75 30                	jne    0x483de0
  483db0:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  483db6:	8b 82 d0 00 00 00    	mov    0xd0(%rdx),%eax
  483dbc:	50                   	push   %rax
  483dbd:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  483dc3:	8b 91 14 02 00 00    	mov    0x214(%rcx),%edx
  483dc9:	52                   	push   %rdx
  483dca:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  483dd0:	e8 ab 66 ff ff       	call   0x47a480
  483dd5:	88 85 87 f5 ff ff    	mov    %al,-0xa79(%rbp)
  483ddb:	e9 7d 03 00 00       	jmp    0x48415d
  483de0:	68 64 27 66 00       	push   $0x662764
  483de5:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  483deb:	81 c1 80 00 00 00    	add    $0x80,%ecx
  483df1:	e8 ba ff f8 ff       	call   0x413db0
  483df6:	85 c0                	test   %eax,%eax
  483df8:	75 30                	jne    0x483e2a
  483dfa:	8b 85 5c f4 ff ff    	mov    -0xba4(%rbp),%eax
  483e00:	8b 88 d0 00 00 00    	mov    0xd0(%rax),%ecx
  483e06:	51                   	push   %rcx
  483e07:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  483e0d:	8b 82 14 02 00 00    	mov    0x214(%rdx),%eax
  483e13:	50                   	push   %rax
  483e14:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  483e1a:	e8 61 32 ff ff       	call   0x477080
  483e1f:	88 85 87 f5 ff ff    	mov    %al,-0xa79(%rbp)
  483e25:	e9 33 03 00 00       	jmp    0x48415d
  483e2a:	68 70 27 66 00       	push   $0x662770
  483e2f:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  483e35:	81 c1 80 00 00 00    	add    $0x80,%ecx
  483e3b:	e8 70 ff f8 ff       	call   0x413db0
  483e40:	85 c0                	test   %eax,%eax
  483e42:	74 17                	je     0x483e5b
  483e44:	68 7c 27 66 00       	push   $0x66277c
  483e49:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  483e4f:	83 c1 7c             	add    $0x7c,%ecx
  483e52:	e8 59 ff f8 ff       	call   0x413db0
  483e57:	85 c0                	test   %eax,%eax
  483e59:	75 30                	jne    0x483e8b
  483e5b:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  483e61:	8b 91 d0 00 00 00    	mov    0xd0(%rcx),%edx
  483e67:	52                   	push   %rdx
  483e68:	8b 85 5c f4 ff ff    	mov    -0xba4(%rbp),%eax
  483e6e:	8b 88 14 02 00 00    	mov    0x214(%rax),%ecx
  483e74:	51                   	push   %rcx
  483e75:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  483e7b:	e8 00 32 ff ff       	call   0x477080
  483e80:	88 85 87 f5 ff ff    	mov    %al,-0xa79(%rbp)
  483e86:	e9 d2 02 00 00       	jmp    0x48415d
  483e8b:	68 88 27 66 00       	push   $0x662788
  483e90:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  483e96:	81 c1 80 00 00 00    	add    $0x80,%ecx
  483e9c:	e8 0f ff f8 ff       	call   0x413db0
  483ea1:	85 c0                	test   %eax,%eax
  483ea3:	75 30                	jne    0x483ed5
  483ea5:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  483eab:	8b 82 d0 00 00 00    	mov    0xd0(%rdx),%eax
  483eb1:	50                   	push   %rax
  483eb2:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  483eb8:	8b 91 14 02 00 00    	mov    0x214(%rcx),%edx
  483ebe:	52                   	push   %rdx
  483ebf:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  483ec5:	e8 36 30 ff ff       	call   0x476f00
  483eca:	88 85 87 f5 ff ff    	mov    %al,-0xa79(%rbp)
  483ed0:	e9 88 02 00 00       	jmp    0x48415d
  483ed5:	68 9c 27 66 00       	push   $0x66279c
  483eda:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  483ee0:	81 c1 80 00 00 00    	add    $0x80,%ecx
  483ee6:	e8 c5 fe f8 ff       	call   0x413db0
  483eeb:	85 c0                	test   %eax,%eax
  483eed:	75 30                	jne    0x483f1f
  483eef:	8b 85 5c f4 ff ff    	mov    -0xba4(%rbp),%eax
  483ef5:	8b 88 d0 00 00 00    	mov    0xd0(%rax),%ecx
  483efb:	51                   	push   %rcx
  483efc:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  483f02:	8b 82 14 02 00 00    	mov    0x214(%rdx),%eax
  483f08:	50                   	push   %rax
  483f09:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  483f0f:	e8 ec 2f ff ff       	call   0x476f00
  483f14:	88 85 87 f5 ff ff    	mov    %al,-0xa79(%rbp)
  483f1a:	e9 3e 02 00 00       	jmp    0x48415d
  483f1f:	68 a8 27 66 00       	push   $0x6627a8
  483f24:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  483f2a:	81 c1 80 00 00 00    	add    $0x80,%ecx
  483f30:	e8 7b fe f8 ff       	call   0x413db0
  483f35:	85 c0                	test   %eax,%eax
  483f37:	75 30                	jne    0x483f69
  483f39:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  483f3f:	8b 91 d0 00 00 00    	mov    0xd0(%rcx),%edx
  483f45:	52                   	push   %rdx
  483f46:	8b 85 5c f4 ff ff    	mov    -0xba4(%rbp),%eax
  483f4c:	8b 88 14 02 00 00    	mov    0x214(%rax),%ecx
  483f52:	51                   	push   %rcx
  483f53:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  483f59:	e8 72 28 ff ff       	call   0x4767d0
  483f5e:	88 85 87 f5 ff ff    	mov    %al,-0xa79(%rbp)
  483f64:	e9 f4 01 00 00       	jmp    0x48415d
  483f69:	68 bc 27 66 00       	push   $0x6627bc
  483f6e:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  483f74:	81 c1 80 00 00 00    	add    $0x80,%ecx
  483f7a:	e8 31 fe f8 ff       	call   0x413db0
  483f7f:	85 c0                	test   %eax,%eax
  483f81:	74 1a                	je     0x483f9d
  483f83:	68 d0 27 66 00       	push   $0x6627d0
  483f88:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  483f8e:	81 c1 80 00 00 00    	add    $0x80,%ecx
  483f94:	e8 17 fe f8 ff       	call   0x413db0
  483f99:	85 c0                	test   %eax,%eax
  483f9b:	75 30                	jne    0x483fcd
  483f9d:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  483fa3:	8b 82 d0 00 00 00    	mov    0xd0(%rdx),%eax
  483fa9:	50                   	push   %rax
  483faa:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  483fb0:	8b 91 14 02 00 00    	mov    0x214(%rcx),%edx
  483fb6:	52                   	push   %rdx
  483fb7:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  483fbd:	e8 be 28 ff ff       	call   0x476880
  483fc2:	88 85 87 f5 ff ff    	mov    %al,-0xa79(%rbp)
  483fc8:	e9 90 01 00 00       	jmp    0x48415d
  483fcd:	68 dc 27 66 00       	push   $0x6627dc
  483fd2:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  483fd8:	81 c1 80 00 00 00    	add    $0x80,%ecx
  483fde:	e8 cd fd f8 ff       	call   0x413db0
  483fe3:	85 c0                	test   %eax,%eax
  483fe5:	75 30                	jne    0x484017
  483fe7:	8b 85 5c f4 ff ff    	mov    -0xba4(%rbp),%eax
  483fed:	8b 88 d0 00 00 00    	mov    0xd0(%rax),%ecx
  483ff3:	51                   	push   %rcx
  483ff4:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  483ffa:	8b 82 14 02 00 00    	mov    0x214(%rdx),%eax
  484000:	50                   	push   %rax
  484001:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  484007:	e8 24 2c ff ff       	call   0x476c30
  48400c:	88 85 87 f5 ff ff    	mov    %al,-0xa79(%rbp)
  484012:	e9 46 01 00 00       	jmp    0x48415d
  484017:	68 f0 27 66 00       	push   $0x6627f0
  48401c:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  484022:	81 c1 80 00 00 00    	add    $0x80,%ecx
  484028:	e8 83 fd f8 ff       	call   0x413db0
  48402d:	85 c0                	test   %eax,%eax
  48402f:	0f 85 28 01 00 00    	jne    0x48415d
  484035:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  48403b:	81 b9 d0 00 00 00 00 	cmpl   $0x200000,0xd0(%rcx)
  484042:	00 20 00 
  484045:	0f 85 12 01 00 00    	jne    0x48415d
  48404b:	c7 45 80 00 00 00 00 	movl   $0x0,-0x80(%rbp)
  484052:	eb 09                	jmp    0x48405d
  484054:	8b 55 80             	mov    -0x80(%rbp),%edx
  484057:	83 c2 01             	add    $0x1,%edx
  48405a:	89 55 80             	mov    %edx,-0x80(%rbp)
  48405d:	8b 85 5c f4 ff ff    	mov    -0xba4(%rbp),%eax
  484063:	8b 4d 80             	mov    -0x80(%rbp),%ecx
  484066:	3b 88 d0 00 00 00    	cmp    0xd0(%rax),%ecx
  48406c:	0f 83 88 00 00 00    	jae    0x4840fa
  484072:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  484078:	8b 82 14 02 00 00    	mov    0x214(%rdx),%eax
  48407e:	8b 4d 80             	mov    -0x80(%rbp),%ecx
  484081:	0f b6 14 08          	movzbl (%rax,%rcx,1),%edx
  484085:	83 fa 20             	cmp    $0x20,%edx
  484088:	75 6b                	jne    0x4840f5
  48408a:	8b 85 5c f4 ff ff    	mov    -0xba4(%rbp),%eax
  484090:	8b 88 14 02 00 00    	mov    0x214(%rax),%ecx
  484096:	8b 55 80             	mov    -0x80(%rbp),%edx
  484099:	0f b6 44 11 01       	movzbl 0x1(%rcx,%rdx,1),%eax
  48409e:	83 f8 45             	cmp    $0x45,%eax
  4840a1:	75 52                	jne    0x4840f5
  4840a3:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  4840a9:	8b 91 14 02 00 00    	mov    0x214(%rcx),%edx
  4840af:	8b 45 80             	mov    -0x80(%rbp),%eax
  4840b2:	0f b6 4c 02 02       	movzbl 0x2(%rdx,%rax,1),%ecx
  4840b7:	83 f9 44             	cmp    $0x44,%ecx
  4840ba:	75 39                	jne    0x4840f5
  4840bc:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  4840c2:	8b 82 14 02 00 00    	mov    0x214(%rdx),%eax
  4840c8:	8b 4d 80             	mov    -0x80(%rbp),%ecx
  4840cb:	0f b6 54 08 03       	movzbl 0x3(%rax,%rcx,1),%edx
  4840d0:	83 fa 43             	cmp    $0x43,%edx
  4840d3:	75 20                	jne    0x4840f5
  4840d5:	8b 85 5c f4 ff ff    	mov    -0xba4(%rbp),%eax
  4840db:	8b 88 14 02 00 00    	mov    0x214(%rax),%ecx
  4840e1:	8b 55 80             	mov    -0x80(%rbp),%edx
  4840e4:	0f b6 44 11 04       	movzbl 0x4(%rcx,%rdx,1),%eax
  4840e9:	83 f8 20             	cmp    $0x20,%eax
  4840ec:	75 07                	jne    0x4840f5
  4840ee:	c6 85 33 fc ff ff 01 	movb   $0x1,-0x3cd(%rbp)
  4840f5:	e9 5a ff ff ff       	jmp    0x484054
  4840fa:	0f b6 8d 33 fc ff ff 	movzbl -0x3cd(%rbp),%ecx
  484101:	85 c9                	test   %ecx,%ecx
  484103:	74 2d                	je     0x484132
  484105:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  48410b:	8b 82 d0 00 00 00    	mov    0xd0(%rdx),%eax
  484111:	50                   	push   %rax
  484112:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  484118:	8b 91 14 02 00 00    	mov    0x214(%rcx),%edx
  48411e:	52                   	push   %rdx
  48411f:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  484125:	e8 56 2f ff ff       	call   0x477080
  48412a:	88 85 87 f5 ff ff    	mov    %al,-0xa79(%rbp)
  484130:	eb 2b                	jmp    0x48415d
  484132:	8b 85 5c f4 ff ff    	mov    -0xba4(%rbp),%eax
  484138:	8b 88 d0 00 00 00    	mov    0xd0(%rax),%ecx
  48413e:	51                   	push   %rcx
  48413f:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  484145:	8b 82 14 02 00 00    	mov    0x214(%rdx),%eax
  48414b:	50                   	push   %rax
  48414c:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  484152:	e8 79 25 ff ff       	call   0x4766d0
  484157:	88 85 87 f5 ff ff    	mov    %al,-0xa79(%rbp)
  48415d:	68 f8 27 66 00       	push   $0x6627f8
  484162:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  484168:	81 c1 80 00 00 00    	add    $0x80,%ecx
  48416e:	e8 3d fc f8 ff       	call   0x413db0
  484173:	85 c0                	test   %eax,%eax
  484175:	75 36                	jne    0x4841ad
  484177:	0f b6 8d 87 f5 ff ff 	movzbl -0xa79(%rbp),%ecx
  48417e:	85 c9                	test   %ecx,%ecx
  484180:	75 2b                	jne    0x4841ad
  484182:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  484188:	8b 82 d0 00 00 00    	mov    0xd0(%rdx),%eax
  48418e:	50                   	push   %rax
  48418f:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  484195:	8b 91 14 02 00 00    	mov    0x214(%rcx),%edx
  48419b:	52                   	push   %rdx
  48419c:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  4841a2:	e8 d9 26 ff ff       	call   0x476880
  4841a7:	88 85 87 f5 ff ff    	mov    %al,-0xa79(%rbp)
  4841ad:	8b 85 5c f4 ff ff    	mov    -0xba4(%rbp),%eax
  4841b3:	8b 88 08 01 00 00    	mov    0x108(%rax),%ecx
  4841b9:	81 e1 00 00 00 f0    	and    $0xf0000000,%ecx
  4841bf:	81 f9 00 00 00 d0    	cmp    $0xd0000000,%ecx
  4841c5:	74 32                	je     0x4841f9
  4841c7:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  4841cd:	8b 82 10 01 00 00    	mov    0x110(%rdx),%eax
  4841d3:	25 00 00 00 f0       	and    $0xf0000000,%eax
  4841d8:	3d 00 00 00 d0       	cmp    $0xd0000000,%eax
  4841dd:	74 1a                	je     0x4841f9
  4841df:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  4841e5:	8b 91 18 01 00 00    	mov    0x118(%rcx),%edx
  4841eb:	81 e2 00 00 00 f0    	and    $0xf0000000,%edx
  4841f1:	81 fa 00 00 00 d0    	cmp    $0xd0000000,%edx
  4841f7:	75 07                	jne    0x484200
  4841f9:	c6 85 87 f5 ff ff 01 	movb   $0x1,-0xa79(%rbp)
  484200:	83 bd 28 f7 ff ff 00 	cmpl   $0x0,-0x8d8(%rbp)
  484207:	0f 8e 5a 01 00 00    	jle    0x484367
  48420d:	0f b6 85 87 f5 ff ff 	movzbl -0xa79(%rbp),%eax
  484214:	85 c0                	test   %eax,%eax
  484216:	0f 84 4b 01 00 00    	je     0x484367
  48421c:	68 0c 28 66 00       	push   $0x66280c
  484221:	68 fa 03 00 00       	push   $0x3fa
  484226:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  48422c:	e8 22 a4 17 00       	call   0x5fe653
  484231:	8b c8                	mov    %eax,%ecx
  484233:	e8 1d a5 17 00       	call   0x5fe755
  484238:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  48423e:	c7 81 c8 00 00 00 ff 	movl   $0xff,0xc8(%rcx)
  484245:	00 00 00 
  484248:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  48424e:	8b 82 10 02 00 00    	mov    0x210(%rdx),%eax
  484254:	50                   	push   %rax
  484255:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  48425b:	8b 51 78             	mov    0x78(%rcx),%edx
  48425e:	52                   	push   %rdx
  48425f:	68 08 0d 6d 00       	push   $0x6d0d08
  484264:	51                   	push   %rcx
  484265:	8b cc                	mov    %esp,%ecx
  484267:	89 a5 4c f5 ff ff    	mov    %esp,-0xab4(%rbp)
  48426d:	68 10 28 66 00       	push   $0x662810
  484272:	e8 e9 06 f9 ff       	call   0x414960
  484277:	89 85 04 f4 ff ff    	mov    %eax,-0xbfc(%rbp)
  48427d:	8b 85 04 f4 ff ff    	mov    -0xbfc(%rbp),%eax
  484283:	89 85 00 f4 ff ff    	mov    %eax,-0xc00(%rbp)
  484289:	c6 45 fc 09          	movb   $0x9,-0x4(%rbp)
  48428d:	51                   	push   %rcx
  48428e:	8b cc                	mov    %esp,%ecx
  484290:	89 a5 48 f5 ff ff    	mov    %esp,-0xab8(%rbp)
  484296:	68 24 28 66 00       	push   $0x662824
  48429b:	e8 c0 06 f9 ff       	call   0x414960
  4842a0:	89 85 fc f3 ff ff    	mov    %eax,-0xc04(%rbp)
  4842a6:	8a 0d 05 0d 6d 00    	mov    0x6d0d05(%rip),%cl        # 0xb54fb1
  4842ac:	51                   	push   %rcx
  4842ad:	c6 45 fc 00          	movb   $0x0,-0x4(%rbp)
  4842b1:	e8 9a da f7 ff       	call   0x401d50
  4842b6:	83 c4 18             	add    $0x18,%esp
  4842b9:	6a 40                	push   $0x40
  4842bb:	51                   	push   %rcx
  4842bc:	8b cc                	mov    %esp,%ecx
  4842be:	89 a5 44 f5 ff ff    	mov    %esp,-0xabc(%rbp)
  4842c4:	68 3c 28 66 00       	push   $0x66283c
  4842c9:	e8 92 06 f9 ff       	call   0x414960
  4842ce:	89 85 f8 f3 ff ff    	mov    %eax,-0xc08(%rbp)
  4842d4:	8b 95 f8 f3 ff ff    	mov    -0xc08(%rbp),%edx
  4842da:	89 95 f4 f3 ff ff    	mov    %edx,-0xc0c(%rbp)
  4842e0:	c6 45 fc 0a          	movb   $0xa,-0x4(%rbp)
  4842e4:	51                   	push   %rcx
  4842e5:	8b cc                	mov    %esp,%ecx
  4842e7:	89 a5 40 f5 ff ff    	mov    %esp,-0xac0(%rbp)
  4842ed:	68 44 28 66 00       	push   $0x662844
  4842f2:	e8 69 06 f9 ff       	call   0x414960
  4842f7:	89 85 f0 f3 ff ff    	mov    %eax,-0xc10(%rbp)
  4842fd:	8b 85 f0 f3 ff ff    	mov    -0xc10(%rbp),%eax
  484303:	89 85 ec f3 ff ff    	mov    %eax,-0xc14(%rbp)
  484309:	c6 45 fc 0b          	movb   $0xb,-0x4(%rbp)
  48430d:	51                   	push   %rcx
  48430e:	8b cc                	mov    %esp,%ecx
  484310:	89 a5 3c f5 ff ff    	mov    %esp,-0xac4(%rbp)
  484316:	68 50 28 66 00       	push   $0x662850
  48431b:	e8 40 06 f9 ff       	call   0x414960
  484320:	89 85 e8 f3 ff ff    	mov    %eax,-0xc18(%rbp)
  484326:	8b 8d e8 f3 ff ff    	mov    -0xc18(%rbp),%ecx
  48432c:	89 8d e4 f3 ff ff    	mov    %ecx,-0xc1c(%rbp)
  484332:	c6 45 fc 0c          	movb   $0xc,-0x4(%rbp)
  484336:	51                   	push   %rcx
  484337:	8b cc                	mov    %esp,%ecx
  484339:	89 a5 38 f5 ff ff    	mov    %esp,-0xac8(%rbp)
  48433f:	68 64 28 66 00       	push   $0x662864
  484344:	e8 17 06 f9 ff       	call   0x414960
  484349:	89 85 e0 f3 ff ff    	mov    %eax,-0xc20(%rbp)
  48434f:	8a 15 05 0d 6d 00    	mov    0x6d0d05(%rip),%dl        # 0xb5505a
  484355:	52                   	push   %rdx
  484356:	c6 45 fc 00          	movb   $0x0,-0x4(%rbp)
  48435a:	e8 31 9d f8 ff       	call   0x40e090
  48435f:	83 c4 18             	add    $0x18,%esp
  484362:	e9 19 01 00 00       	jmp    0x484480
  484367:	8b 85 5c f4 ff ff    	mov    -0xba4(%rbp),%eax
  48436d:	8b 88 10 02 00 00    	mov    0x210(%rax),%ecx
  484373:	51                   	push   %rcx
  484374:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  48437a:	8b 42 78             	mov    0x78(%rdx),%eax
  48437d:	50                   	push   %rax
  48437e:	68 08 0d 6d 00       	push   $0x6d0d08
  484383:	51                   	push   %rcx
  484384:	8b cc                	mov    %esp,%ecx
  484386:	89 a5 34 f5 ff ff    	mov    %esp,-0xacc(%rbp)
  48438c:	68 78 28 66 00       	push   $0x662878
  484391:	e8 ca 05 f9 ff       	call   0x414960
  484396:	89 85 dc f3 ff ff    	mov    %eax,-0xc24(%rbp)
  48439c:	8b 8d dc f3 ff ff    	mov    -0xc24(%rbp),%ecx
  4843a2:	89 8d d8 f3 ff ff    	mov    %ecx,-0xc28(%rbp)
  4843a8:	c6 45 fc 0d          	movb   $0xd,-0x4(%rbp)
  4843ac:	51                   	push   %rcx
  4843ad:	8b cc                	mov    %esp,%ecx
  4843af:	89 a5 30 f5 ff ff    	mov    %esp,-0xad0(%rbp)
  4843b5:	68 a8 28 66 00       	push   $0x6628a8
  4843ba:	e8 a1 05 f9 ff       	call   0x414960
  4843bf:	89 85 d4 f3 ff ff    	mov    %eax,-0xc2c(%rbp)
  4843c5:	8a 15 05 0d 6d 00    	mov    0x6d0d05(%rip),%dl        # 0xb550d0
  4843cb:	52                   	push   %rdx
  4843cc:	c6 45 fc 00          	movb   $0x0,-0x4(%rbp)
  4843d0:	e8 7b d9 f7 ff       	call   0x401d50
  4843d5:	83 c4 18             	add    $0x18,%esp
  4843d8:	6a 40                	push   $0x40
  4843da:	51                   	push   %rcx
  4843db:	8b cc                	mov    %esp,%ecx
  4843dd:	89 a5 2c f5 ff ff    	mov    %esp,-0xad4(%rbp)
  4843e3:	68 e0 28 66 00       	push   $0x6628e0
  4843e8:	e8 73 05 f9 ff       	call   0x414960
  4843ed:	89 85 d0 f3 ff ff    	mov    %eax,-0xc30(%rbp)
  4843f3:	8b 85 d0 f3 ff ff    	mov    -0xc30(%rbp),%eax
  4843f9:	89 85 cc f3 ff ff    	mov    %eax,-0xc34(%rbp)
  4843ff:	c6 45 fc 0e          	movb   $0xe,-0x4(%rbp)
  484403:	51                   	push   %rcx
  484404:	8b cc                	mov    %esp,%ecx
  484406:	89 a5 28 f5 ff ff    	mov    %esp,-0xad8(%rbp)
  48440c:	68 e8 28 66 00       	push   $0x6628e8
  484411:	e8 4a 05 f9 ff       	call   0x414960
  484416:	89 85 c8 f3 ff ff    	mov    %eax,-0xc38(%rbp)
  48441c:	8b 8d c8 f3 ff ff    	mov    -0xc38(%rbp),%ecx
  484422:	89 8d c4 f3 ff ff    	mov    %ecx,-0xc3c(%rbp)
  484428:	c6 45 fc 0f          	movb   $0xf,-0x4(%rbp)
  48442c:	51                   	push   %rcx
  48442d:	8b cc                	mov    %esp,%ecx
  48442f:	89 a5 24 f5 ff ff    	mov    %esp,-0xadc(%rbp)
  484435:	68 f4 28 66 00       	push   $0x6628f4
  48443a:	e8 21 05 f9 ff       	call   0x414960
  48443f:	89 85 c0 f3 ff ff    	mov    %eax,-0xc40(%rbp)
  484445:	8b 95 c0 f3 ff ff    	mov    -0xc40(%rbp),%edx
  48444b:	89 95 bc f3 ff ff    	mov    %edx,-0xc44(%rbp)
  484451:	c6 45 fc 10          	movb   $0x10,-0x4(%rbp)
  484455:	51                   	push   %rcx
  484456:	8b cc                	mov    %esp,%ecx
  484458:	89 a5 20 f5 ff ff    	mov    %esp,-0xae0(%rbp)
  48445e:	68 20 29 66 00       	push   $0x662920
  484463:	e8 f8 04 f9 ff       	call   0x414960
  484468:	89 85 b8 f3 ff ff    	mov    %eax,-0xc48(%rbp)
  48446e:	a0 05 0d 6d 00 50 c6 	movabs 0xfc45c650006d0d05,%al
  484475:	45 fc 
  484477:	00 e8                	add    %ch,%al
  484479:	13 9c f8 ff 83 c4 18 	adc    0x18c483ff(%rax,%rdi,8),%ebx
  484480:	e9 7c 16 00 00       	jmp    0x485b01
  484485:	68 58 29 66 00       	push   $0x662958
  48448a:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  484490:	81 c1 80 00 00 00    	add    $0x80,%ecx
  484496:	e8 15 f9 f8 ff       	call   0x413db0
  48449b:	85 c0                	test   %eax,%eax
  48449d:	75 29                	jne    0x4844c8
  48449f:	c6 85 b0 f9 ff ff c3 	movb   $0xc3,-0x650(%rbp)
  4844a6:	c6 85 b1 f9 ff ff 01 	movb   $0x1,-0x64f(%rbp)
  4844ad:	8d 8d 3b fa ff ff    	lea    -0x5c5(%rbp),%ecx
  4844b3:	51                   	push   %rcx
  4844b4:	6a 02                	push   $0x2
  4844b6:	8d 95 b0 f9 ff ff    	lea    -0x650(%rbp),%edx
  4844bc:	52                   	push   %rdx
  4844bd:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  4844c3:	e8 28 28 00 00       	call   0x486cf0
  4844c8:	68 de 00 00 00       	push   $0xde
  4844cd:	68 e0 00 00 00       	push   $0xe0
  4844d2:	8d 85 34 fc ff ff    	lea    -0x3cc(%rbp),%eax
  4844d8:	50                   	push   %rax
  4844d9:	8d 8d 2c f8 ff ff    	lea    -0x7d4(%rbp),%ecx
  4844df:	51                   	push   %rcx
  4844e0:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  4844e6:	8b 82 20 02 00 00    	mov    0x220(%rdx),%eax
  4844ec:	50                   	push   %rax
  4844ed:	8d 8d 2c f7 ff ff    	lea    -0x8d4(%rbp),%ecx
  4844f3:	51                   	push   %rcx
  4844f4:	8d 95 ec f5 ff ff    	lea    -0xa14(%rbp),%edx
  4844fa:	52                   	push   %rdx
  4844fb:	e8 00 d9 f7 ff       	call   0x401e00
  484500:	83 c4 1c             	add    $0x1c,%esp
  484503:	85 c0                	test   %eax,%eax
  484505:	75 17                	jne    0x48451e
  484507:	c7 45 fc ff ff ff ff 	movl   $0xffffffff,-0x4(%rbp)
  48450e:	8d 8d 28 f8 ff ff    	lea    -0x7d8(%rbp),%ecx
  484514:	e8 07 ce f7 ff       	call   0x401320
  484519:	e9 99 16 00 00       	jmp    0x485bb7
  48451e:	6a 26                	push   $0x26
  484520:	6a 28                	push   $0x28
  484522:	8d 85 f4 f6 ff ff    	lea    -0x90c(%rbp),%eax
  484528:	50                   	push   %rax
  484529:	8d 8d b4 f5 ff ff    	lea    -0xa4c(%rbp),%ecx
  48452f:	51                   	push   %rcx
  484530:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  484536:	8b 82 20 02 00 00    	mov    0x220(%rdx),%eax
  48453c:	50                   	push   %rax
  48453d:	8d 8d 2c f7 ff ff    	lea    -0x8d4(%rbp),%ecx
  484543:	51                   	push   %rcx
  484544:	8d 95 ec f5 ff ff    	lea    -0xa14(%rbp),%edx
  48454a:	52                   	push   %rdx
  48454b:	e8 b0 d8 f7 ff       	call   0x401e00
  484550:	83 c4 1c             	add    $0x1c,%esp
  484553:	85 c0                	test   %eax,%eax
  484555:	75 17                	jne    0x48456e
  484557:	c7 45 fc ff ff ff ff 	movl   $0xffffffff,-0x4(%rbp)
  48455e:	8d 8d 28 f8 ff ff    	lea    -0x7d8(%rbp),%ecx
  484564:	e8 b7 cd f7 ff       	call   0x401320
  484569:	e9 49 16 00 00       	jmp    0x485bb7
  48456e:	6a 20                	push   $0x20
  484570:	6a 20                	push   $0x20
  484572:	8d 85 ec fa ff ff    	lea    -0x514(%rbp),%eax
  484578:	50                   	push   %rax
  484579:	8d 8d 0c fb ff ff    	lea    -0x4f4(%rbp),%ecx
  48457f:	51                   	push   %rcx
  484580:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  484586:	8b 82 20 02 00 00    	mov    0x220(%rdx),%eax
  48458c:	50                   	push   %rax
  48458d:	8d 8d 2c f7 ff ff    	lea    -0x8d4(%rbp),%ecx
  484593:	51                   	push   %rcx
  484594:	8d 95 ec f5 ff ff    	lea    -0xa14(%rbp),%edx
  48459a:	52                   	push   %rdx
  48459b:	e8 60 d8 f7 ff       	call   0x401e00
  4845a0:	83 c4 1c             	add    $0x1c,%esp
  4845a3:	85 c0                	test   %eax,%eax
  4845a5:	75 17                	jne    0x4845be
  4845a7:	c7 45 fc ff ff ff ff 	movl   $0xffffffff,-0x4(%rbp)
  4845ae:	8d 8d 28 f8 ff ff    	lea    -0x7d8(%rbp),%ecx
  4845b4:	e8 67 cd f7 ff       	call   0x401320
  4845b9:	e9 f9 15 00 00       	jmp    0x485bb7
  4845be:	8d 85 3b fa ff ff    	lea    -0x5c5(%rbp),%eax
  4845c4:	50                   	push   %rax
  4845c5:	68 de 00 00 00       	push   $0xde
  4845ca:	8d 8d 34 fc ff ff    	lea    -0x3cc(%rbp),%ecx
  4845d0:	51                   	push   %rcx
  4845d1:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  4845d7:	e8 14 27 00 00       	call   0x486cf0
  4845dc:	89 85 28 f7 ff ff    	mov    %eax,-0x8d8(%rbp)
  4845e2:	8d 95 3b fa ff ff    	lea    -0x5c5(%rbp),%edx
  4845e8:	52                   	push   %rdx
  4845e9:	6a 26                	push   $0x26
  4845eb:	8d 85 f4 f6 ff ff    	lea    -0x90c(%rbp),%eax
  4845f1:	50                   	push   %rax
  4845f2:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  4845f8:	e8 f3 26 00 00       	call   0x486cf0
  4845fd:	03 85 28 f7 ff ff    	add    -0x8d8(%rbp),%eax
  484603:	89 85 28 f7 ff ff    	mov    %eax,-0x8d8(%rbp)
  484609:	8d 8d 3b fa ff ff    	lea    -0x5c5(%rbp),%ecx
  48460f:	51                   	push   %rcx
  484610:	6a 20                	push   $0x20
  484612:	8d 95 ec fa ff ff    	lea    -0x514(%rbp),%edx
  484618:	52                   	push   %rdx
  484619:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  48461f:	e8 cc 26 00 00       	call   0x486cf0
  484624:	03 85 28 f7 ff ff    	add    -0x8d8(%rbp),%eax
  48462a:	89 85 28 f7 ff ff    	mov    %eax,-0x8d8(%rbp)
  484630:	8b 85 5c f4 ff ff    	mov    -0xba4(%rbp),%eax
  484636:	8b 88 08 01 00 00    	mov    0x108(%rax),%ecx
  48463c:	81 e1 00 00 00 f0    	and    $0xf0000000,%ecx
  484642:	81 f9 00 00 00 e0    	cmp    $0xe0000000,%ecx
  484648:	74 17                	je     0x484661
  48464a:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  484650:	8b 82 08 01 00 00    	mov    0x108(%rdx),%eax
  484656:	25 00 00 00 f0       	and    $0xf0000000,%eax
  48465b:	0f 85 99 00 00 00    	jne    0x4846fa
  484661:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  484667:	8b 91 08 01 00 00    	mov    0x108(%rcx),%edx
  48466d:	81 e2 ff ff ff 0f    	and    $0xfffffff,%edx
  484673:	8b 85 5c f4 ff ff    	mov    -0xba4(%rbp),%eax
  484679:	89 90 08 01 00 00    	mov    %edx,0x108(%rax)
  48467f:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  484685:	83 b9 08 01 00 00 00 	cmpl   $0x0,0x108(%rcx)
  48468c:	74 4f                	je     0x4846dd
  48468e:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  484694:	83 ba 0c 01 00 00 00 	cmpl   $0x0,0x10c(%rdx)
  48469b:	74 40                	je     0x4846dd
  48469d:	8b 85 5c f4 ff ff    	mov    -0xba4(%rbp),%eax
  4846a3:	8b 88 08 01 00 00    	mov    0x108(%rax),%ecx
  4846a9:	89 4d 80             	mov    %ecx,-0x80(%rbp)
  4846ac:	eb 09                	jmp    0x4846b7
  4846ae:	8b 55 80             	mov    -0x80(%rbp),%edx
  4846b1:	83 c2 01             	add    $0x1,%edx
  4846b4:	89 55 80             	mov    %edx,-0x80(%rbp)
  4846b7:	8b 85 5c f4 ff ff    	mov    -0xba4(%rbp),%eax
  4846bd:	8b 4d 80             	mov    -0x80(%rbp),%ecx
  4846c0:	3b 88 0c 01 00 00    	cmp    0x10c(%rax),%ecx
  4846c6:	73 15                	jae    0x4846dd
  4846c8:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  4846ce:	8b 82 14 02 00 00    	mov    0x214(%rdx),%eax
  4846d4:	8b 4d 80             	mov    -0x80(%rbp),%ecx
  4846d7:	c6 04 08 00          	movb   $0x0,(%rax,%rcx,1)
  4846db:	eb d1                	jmp    0x4846ae
  4846dd:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  4846e3:	8b 82 08 01 00 00    	mov    0x108(%rdx),%eax
  4846e9:	0d 00 00 00 e0       	or     $0xe0000000,%eax
  4846ee:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  4846f4:	89 81 08 01 00 00    	mov    %eax,0x108(%rcx)
  4846fa:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  484700:	8b 82 10 01 00 00    	mov    0x110(%rdx),%eax
  484706:	25 00 00 00 f0       	and    $0xf0000000,%eax
  48470b:	3d 00 00 00 e0       	cmp    $0xe0000000,%eax
  484710:	74 18                	je     0x48472a
  484712:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  484718:	8b 91 10 01 00 00    	mov    0x110(%rcx),%edx
  48471e:	81 e2 00 00 00 f0    	and    $0xf0000000,%edx
  484724:	0f 85 9a 00 00 00    	jne    0x4847c4
  48472a:	8b 85 5c f4 ff ff    	mov    -0xba4(%rbp),%eax
  484730:	8b 88 10 01 00 00    	mov    0x110(%rax),%ecx
  484736:	81 e1 ff ff ff 0f    	and    $0xfffffff,%ecx
  48473c:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  484742:	89 8a 10 01 00 00    	mov    %ecx,0x110(%rdx)
  484748:	8b 85 5c f4 ff ff    	mov    -0xba4(%rbp),%eax
  48474e:	83 b8 10 01 00 00 00 	cmpl   $0x0,0x110(%rax)
  484755:	74 4f                	je     0x4847a6
  484757:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  48475d:	83 b9 14 01 00 00 00 	cmpl   $0x0,0x114(%rcx)
  484764:	74 40                	je     0x4847a6
  484766:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  48476c:	8b 82 10 01 00 00    	mov    0x110(%rdx),%eax
  484772:	89 45 80             	mov    %eax,-0x80(%rbp)
  484775:	eb 09                	jmp    0x484780
  484777:	8b 4d 80             	mov    -0x80(%rbp),%ecx
  48477a:	83 c1 01             	add    $0x1,%ecx
  48477d:	89 4d 80             	mov    %ecx,-0x80(%rbp)
  484780:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  484786:	8b 45 80             	mov    -0x80(%rbp),%eax
  484789:	3b 82 14 01 00 00    	cmp    0x114(%rdx),%eax
  48478f:	73 15                	jae    0x4847a6
  484791:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  484797:	8b 91 14 02 00 00    	mov    0x214(%rcx),%edx
  48479d:	8b 45 80             	mov    -0x80(%rbp),%eax
  4847a0:	c6 04 02 00          	movb   $0x0,(%rdx,%rax,1)
  4847a4:	eb d1                	jmp    0x484777
  4847a6:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  4847ac:	8b 91 10 01 00 00    	mov    0x110(%rcx),%edx
  4847b2:	81 ca 00 00 00 e0    	or     $0xe0000000,%edx
  4847b8:	8b 85 5c f4 ff ff    	mov    -0xba4(%rbp),%eax
  4847be:	89 90 10 01 00 00    	mov    %edx,0x110(%rax)
  4847c4:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  4847ca:	8b 91 18 01 00 00    	mov    0x118(%rcx),%edx
  4847d0:	81 e2 00 00 00 f0    	and    $0xf0000000,%edx
  4847d6:	81 fa 00 00 00 e0    	cmp    $0xe0000000,%edx
  4847dc:	74 18                	je     0x4847f6
  4847de:	8b 85 5c f4 ff ff    	mov    -0xba4(%rbp),%eax
  4847e4:	8b 88 18 01 00 00    	mov    0x118(%rax),%ecx
  4847ea:	81 e1 00 00 00 f0    	and    $0xf0000000,%ecx
  4847f0:	0f 85 99 00 00 00    	jne    0x48488f
  4847f6:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  4847fc:	8b 82 18 01 00 00    	mov    0x118(%rdx),%eax
  484802:	25 ff ff ff 0f       	and    $0xfffffff,%eax
  484807:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  48480d:	89 81 18 01 00 00    	mov    %eax,0x118(%rcx)
  484813:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  484819:	83 ba 18 01 00 00 00 	cmpl   $0x0,0x118(%rdx)
  484820:	74 4f                	je     0x484871
  484822:	8b 85 5c f4 ff ff    	mov    -0xba4(%rbp),%eax
  484828:	83 b8 1c 01 00 00 00 	cmpl   $0x0,0x11c(%rax)
  48482f:	74 40                	je     0x484871
  484831:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  484837:	8b 91 18 01 00 00    	mov    0x118(%rcx),%edx
  48483d:	89 55 80             	mov    %edx,-0x80(%rbp)
  484840:	eb 09                	jmp    0x48484b
  484842:	8b 45 80             	mov    -0x80(%rbp),%eax
  484845:	83 c0 01             	add    $0x1,%eax
  484848:	89 45 80             	mov    %eax,-0x80(%rbp)
  48484b:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  484851:	8b 55 80             	mov    -0x80(%rbp),%edx
  484854:	3b 91 1c 01 00 00    	cmp    0x11c(%rcx),%edx
  48485a:	73 15                	jae    0x484871
  48485c:	8b 85 5c f4 ff ff    	mov    -0xba4(%rbp),%eax
  484862:	8b 88 14 02 00 00    	mov    0x214(%rax),%ecx
  484868:	8b 55 80             	mov    -0x80(%rbp),%edx
  48486b:	c6 04 11 00          	movb   $0x0,(%rcx,%rdx,1)
  48486f:	eb d1                	jmp    0x484842
  484871:	8b 85 5c f4 ff ff    	mov    -0xba4(%rbp),%eax
  484877:	8b 88 18 01 00 00    	mov    0x118(%rax),%ecx
  48487d:	81 c9 00 00 00 e0    	or     $0xe0000000,%ecx
  484883:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  484889:	89 8a 18 01 00 00    	mov    %ecx,0x118(%rdx)
  48488f:	8b 85 5c f4 ff ff    	mov    -0xba4(%rbp),%eax
  484895:	8b 88 20 01 00 00    	mov    0x120(%rax),%ecx
  48489b:	81 e1 00 00 00 f0    	and    $0xf0000000,%ecx
  4848a1:	81 f9 00 00 00 e0    	cmp    $0xe0000000,%ecx
  4848a7:	74 17                	je     0x4848c0
  4848a9:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  4848af:	8b 82 20 01 00 00    	mov    0x120(%rdx),%eax
  4848b5:	25 00 00 00 f0       	and    $0xf0000000,%eax
  4848ba:	0f 85 99 00 00 00    	jne    0x484959
  4848c0:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  4848c6:	8b 91 20 01 00 00    	mov    0x120(%rcx),%edx
  4848cc:	81 e2 ff ff ff 0f    	and    $0xfffffff,%edx
  4848d2:	8b 85 5c f4 ff ff    	mov    -0xba4(%rbp),%eax
  4848d8:	89 90 20 01 00 00    	mov    %edx,0x120(%rax)
  4848de:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  4848e4:	83 b9 20 01 00 00 00 	cmpl   $0x0,0x120(%rcx)
  4848eb:	74 4f                	je     0x48493c
  4848ed:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  4848f3:	83 ba 24 01 00 00 00 	cmpl   $0x0,0x124(%rdx)
  4848fa:	74 40                	je     0x48493c
  4848fc:	8b 85 5c f4 ff ff    	mov    -0xba4(%rbp),%eax
  484902:	8b 88 20 01 00 00    	mov    0x120(%rax),%ecx
  484908:	89 4d 80             	mov    %ecx,-0x80(%rbp)
  48490b:	eb 09                	jmp    0x484916
  48490d:	8b 55 80             	mov    -0x80(%rbp),%edx
  484910:	83 c2 01             	add    $0x1,%edx
  484913:	89 55 80             	mov    %edx,-0x80(%rbp)
  484916:	8b 85 5c f4 ff ff    	mov    -0xba4(%rbp),%eax
  48491c:	8b 4d 80             	mov    -0x80(%rbp),%ecx
  48491f:	3b 88 24 01 00 00    	cmp    0x124(%rax),%ecx
  484925:	73 15                	jae    0x48493c
  484927:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  48492d:	8b 82 14 02 00 00    	mov    0x214(%rdx),%eax
  484933:	8b 4d 80             	mov    -0x80(%rbp),%ecx
  484936:	c6 04 08 00          	movb   $0x0,(%rax,%rcx,1)
  48493a:	eb d1                	jmp    0x48490d
  48493c:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  484942:	8b 82 20 01 00 00    	mov    0x120(%rdx),%eax
  484948:	0d 00 00 00 e0       	or     $0xe0000000,%eax
  48494d:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  484953:	89 81 20 01 00 00    	mov    %eax,0x120(%rcx)
  484959:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  48495f:	8b 82 28 01 00 00    	mov    0x128(%rdx),%eax
  484965:	25 00 00 00 f0       	and    $0xf0000000,%eax
  48496a:	3d 00 00 00 e0       	cmp    $0xe0000000,%eax
  48496f:	74 18                	je     0x484989
  484971:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  484977:	8b 91 28 01 00 00    	mov    0x128(%rcx),%edx
  48497d:	81 e2 00 00 00 f0    	and    $0xf0000000,%edx
  484983:	0f 85 9a 00 00 00    	jne    0x484a23
  484989:	8b 85 5c f4 ff ff    	mov    -0xba4(%rbp),%eax
  48498f:	8b 88 28 01 00 00    	mov    0x128(%rax),%ecx
  484995:	81 e1 ff ff ff 0f    	and    $0xfffffff,%ecx
  48499b:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  4849a1:	89 8a 28 01 00 00    	mov    %ecx,0x128(%rdx)
  4849a7:	8b 85 5c f4 ff ff    	mov    -0xba4(%rbp),%eax
  4849ad:	83 b8 28 01 00 00 00 	cmpl   $0x0,0x128(%rax)
  4849b4:	74 4f                	je     0x484a05
  4849b6:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  4849bc:	83 b9 2c 01 00 00 00 	cmpl   $0x0,0x12c(%rcx)
  4849c3:	74 40                	je     0x484a05
  4849c5:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  4849cb:	8b 82 28 01 00 00    	mov    0x128(%rdx),%eax
  4849d1:	89 45 80             	mov    %eax,-0x80(%rbp)
  4849d4:	eb 09                	jmp    0x4849df
  4849d6:	8b 4d 80             	mov    -0x80(%rbp),%ecx
  4849d9:	83 c1 01             	add    $0x1,%ecx
  4849dc:	89 4d 80             	mov    %ecx,-0x80(%rbp)
  4849df:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  4849e5:	8b 45 80             	mov    -0x80(%rbp),%eax
  4849e8:	3b 82 2c 01 00 00    	cmp    0x12c(%rdx),%eax
  4849ee:	73 15                	jae    0x484a05
  4849f0:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  4849f6:	8b 91 14 02 00 00    	mov    0x214(%rcx),%edx
  4849fc:	8b 45 80             	mov    -0x80(%rbp),%eax
  4849ff:	c6 04 02 00          	movb   $0x0,(%rdx,%rax,1)
  484a03:	eb d1                	jmp    0x4849d6
  484a05:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  484a0b:	8b 91 28 01 00 00    	mov    0x128(%rcx),%edx
  484a11:	81 ca 00 00 00 e0    	or     $0xe0000000,%edx
  484a17:	8b 85 5c f4 ff ff    	mov    -0xba4(%rbp),%eax
  484a1d:	89 90 28 01 00 00    	mov    %edx,0x128(%rax)
  484a23:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  484a29:	8b 91 30 01 00 00    	mov    0x130(%rcx),%edx
  484a2f:	81 e2 00 00 00 f0    	and    $0xf0000000,%edx
  484a35:	81 fa 00 00 00 e0    	cmp    $0xe0000000,%edx
  484a3b:	74 18                	je     0x484a55
  484a3d:	8b 85 5c f4 ff ff    	mov    -0xba4(%rbp),%eax
  484a43:	8b 88 30 01 00 00    	mov    0x130(%rax),%ecx
  484a49:	81 e1 00 00 00 f0    	and    $0xf0000000,%ecx
  484a4f:	0f 85 99 00 00 00    	jne    0x484aee
  484a55:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  484a5b:	8b 82 30 01 00 00    	mov    0x130(%rdx),%eax
  484a61:	25 ff ff ff 0f       	and    $0xfffffff,%eax
  484a66:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  484a6c:	89 81 30 01 00 00    	mov    %eax,0x130(%rcx)
  484a72:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  484a78:	83 ba 30 01 00 00 00 	cmpl   $0x0,0x130(%rdx)
  484a7f:	74 4f                	je     0x484ad0
  484a81:	8b 85 5c f4 ff ff    	mov    -0xba4(%rbp),%eax
  484a87:	83 b8 34 01 00 00 00 	cmpl   $0x0,0x134(%rax)
  484a8e:	74 40                	je     0x484ad0
  484a90:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  484a96:	8b 91 30 01 00 00    	mov    0x130(%rcx),%edx
  484a9c:	89 55 80             	mov    %edx,-0x80(%rbp)
  484a9f:	eb 09                	jmp    0x484aaa
  484aa1:	8b 45 80             	mov    -0x80(%rbp),%eax
  484aa4:	83 c0 01             	add    $0x1,%eax
  484aa7:	89 45 80             	mov    %eax,-0x80(%rbp)
  484aaa:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  484ab0:	8b 55 80             	mov    -0x80(%rbp),%edx
  484ab3:	3b 91 34 01 00 00    	cmp    0x134(%rcx),%edx
  484ab9:	73 15                	jae    0x484ad0
  484abb:	8b 85 5c f4 ff ff    	mov    -0xba4(%rbp),%eax
  484ac1:	8b 88 14 02 00 00    	mov    0x214(%rax),%ecx
  484ac7:	8b 55 80             	mov    -0x80(%rbp),%edx
  484aca:	c6 04 11 00          	movb   $0x0,(%rcx,%rdx,1)
  484ace:	eb d1                	jmp    0x484aa1
  484ad0:	8b 85 5c f4 ff ff    	mov    -0xba4(%rbp),%eax
  484ad6:	8b 88 30 01 00 00    	mov    0x130(%rax),%ecx
  484adc:	81 c9 00 00 00 e0    	or     $0xe0000000,%ecx
  484ae2:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  484ae8:	89 8a 30 01 00 00    	mov    %ecx,0x130(%rdx)
  484aee:	8b 85 5c f4 ff ff    	mov    -0xba4(%rbp),%eax
  484af4:	8b 88 38 01 00 00    	mov    0x138(%rax),%ecx
  484afa:	81 e1 00 00 00 f0    	and    $0xf0000000,%ecx
  484b00:	81 f9 00 00 00 e0    	cmp    $0xe0000000,%ecx
  484b06:	74 17                	je     0x484b1f
  484b08:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  484b0e:	8b 82 38 01 00 00    	mov    0x138(%rdx),%eax
  484b14:	25 00 00 00 f0       	and    $0xf0000000,%eax
  484b19:	0f 85 99 00 00 00    	jne    0x484bb8
  484b1f:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  484b25:	8b 91 38 01 00 00    	mov    0x138(%rcx),%edx
  484b2b:	81 e2 ff ff ff 0f    	and    $0xfffffff,%edx
  484b31:	8b 85 5c f4 ff ff    	mov    -0xba4(%rbp),%eax
  484b37:	89 90 38 01 00 00    	mov    %edx,0x138(%rax)
  484b3d:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  484b43:	83 b9 38 01 00 00 00 	cmpl   $0x0,0x138(%rcx)
  484b4a:	74 4f                	je     0x484b9b
  484b4c:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  484b52:	83 ba 3c 01 00 00 00 	cmpl   $0x0,0x13c(%rdx)
  484b59:	74 40                	je     0x484b9b
  484b5b:	8b 85 5c f4 ff ff    	mov    -0xba4(%rbp),%eax
  484b61:	8b 88 38 01 00 00    	mov    0x138(%rax),%ecx
  484b67:	89 4d 80             	mov    %ecx,-0x80(%rbp)
  484b6a:	eb 09                	jmp    0x484b75
  484b6c:	8b 55 80             	mov    -0x80(%rbp),%edx
  484b6f:	83 c2 01             	add    $0x1,%edx
  484b72:	89 55 80             	mov    %edx,-0x80(%rbp)
  484b75:	8b 85 5c f4 ff ff    	mov    -0xba4(%rbp),%eax
  484b7b:	8b 4d 80             	mov    -0x80(%rbp),%ecx
  484b7e:	3b 88 3c 01 00 00    	cmp    0x13c(%rax),%ecx
  484b84:	73 15                	jae    0x484b9b
  484b86:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  484b8c:	8b 82 14 02 00 00    	mov    0x214(%rdx),%eax
  484b92:	8b 4d 80             	mov    -0x80(%rbp),%ecx
  484b95:	c6 04 08 00          	movb   $0x0,(%rax,%rcx,1)
  484b99:	eb d1                	jmp    0x484b6c
  484b9b:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  484ba1:	8b 82 38 01 00 00    	mov    0x138(%rdx),%eax
  484ba7:	0d 00 00 00 e0       	or     $0xe0000000,%eax
  484bac:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  484bb2:	89 81 38 01 00 00    	mov    %eax,0x138(%rcx)
  484bb8:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  484bbe:	8b 82 40 01 00 00    	mov    0x140(%rdx),%eax
  484bc4:	25 00 00 00 f0       	and    $0xf0000000,%eax
  484bc9:	3d 00 00 00 e0       	cmp    $0xe0000000,%eax
  484bce:	74 18                	je     0x484be8
  484bd0:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  484bd6:	8b 91 40 01 00 00    	mov    0x140(%rcx),%edx
  484bdc:	81 e2 00 00 00 f0    	and    $0xf0000000,%edx
  484be2:	0f 85 9a 00 00 00    	jne    0x484c82
  484be8:	8b 85 5c f4 ff ff    	mov    -0xba4(%rbp),%eax
  484bee:	8b 88 40 01 00 00    	mov    0x140(%rax),%ecx
  484bf4:	81 e1 ff ff ff 0f    	and    $0xfffffff,%ecx
  484bfa:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  484c00:	89 8a 40 01 00 00    	mov    %ecx,0x140(%rdx)
  484c06:	8b 85 5c f4 ff ff    	mov    -0xba4(%rbp),%eax
  484c0c:	83 b8 40 01 00 00 00 	cmpl   $0x0,0x140(%rax)
  484c13:	74 4f                	je     0x484c64
  484c15:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  484c1b:	83 b9 44 01 00 00 00 	cmpl   $0x0,0x144(%rcx)
  484c22:	74 40                	je     0x484c64
  484c24:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  484c2a:	8b 82 40 01 00 00    	mov    0x140(%rdx),%eax
  484c30:	89 45 80             	mov    %eax,-0x80(%rbp)
  484c33:	eb 09                	jmp    0x484c3e
  484c35:	8b 4d 80             	mov    -0x80(%rbp),%ecx
  484c38:	83 c1 01             	add    $0x1,%ecx
  484c3b:	89 4d 80             	mov    %ecx,-0x80(%rbp)
  484c3e:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  484c44:	8b 45 80             	mov    -0x80(%rbp),%eax
  484c47:	3b 82 44 01 00 00    	cmp    0x144(%rdx),%eax
  484c4d:	73 15                	jae    0x484c64
  484c4f:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  484c55:	8b 91 14 02 00 00    	mov    0x214(%rcx),%edx
  484c5b:	8b 45 80             	mov    -0x80(%rbp),%eax
  484c5e:	c6 04 02 00          	movb   $0x0,(%rdx,%rax,1)
  484c62:	eb d1                	jmp    0x484c35
  484c64:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  484c6a:	8b 91 40 01 00 00    	mov    0x140(%rcx),%edx
  484c70:	81 ca 00 00 00 e0    	or     $0xe0000000,%edx
  484c76:	8b 85 5c f4 ff ff    	mov    -0xba4(%rbp),%eax
  484c7c:	89 90 40 01 00 00    	mov    %edx,0x140(%rax)
  484c82:	68 64 29 66 00       	push   $0x662964
  484c87:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  484c8d:	81 c1 80 00 00 00    	add    $0x80,%ecx
  484c93:	e8 18 f1 f8 ff       	call   0x413db0
  484c98:	85 c0                	test   %eax,%eax
  484c9a:	75 2a                	jne    0x484cc6
  484c9c:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  484ca2:	8b 91 d0 00 00 00    	mov    0xd0(%rcx),%edx
  484ca8:	52                   	push   %rdx
  484ca9:	8b 85 5c f4 ff ff    	mov    -0xba4(%rbp),%eax
  484caf:	8b 88 14 02 00 00    	mov    0x214(%rax),%ecx
  484cb5:	51                   	push   %rcx
  484cb6:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  484cbc:	e8 1f a0 ff ff       	call   0x47ece0
  484cc1:	e9 a7 02 00 00       	jmp    0x484f6d
  484cc6:	68 70 29 66 00       	push   $0x662970
  484ccb:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  484cd1:	81 c1 80 00 00 00    	add    $0x80,%ecx
  484cd7:	e8 d4 f0 f8 ff       	call   0x413db0
  484cdc:	85 c0                	test   %eax,%eax
  484cde:	0f 85 f2 00 00 00    	jne    0x484dd6
  484ce4:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  484cea:	81 ba d0 00 00 00 00 	cmpl   $0x200000,0xd0(%rdx)
  484cf1:	00 20 00 
  484cf4:	0f 85 dc 00 00 00    	jne    0x484dd6
  484cfa:	c7 45 80 00 00 00 00 	movl   $0x0,-0x80(%rbp)
  484d01:	eb 09                	jmp    0x484d0c
  484d03:	8b 45 80             	mov    -0x80(%rbp),%eax
  484d06:	83 c0 01             	add    $0x1,%eax
  484d09:	89 45 80             	mov    %eax,-0x80(%rbp)
  484d0c:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  484d12:	8b 55 80             	mov    -0x80(%rbp),%edx
  484d15:	3b 91 d0 00 00 00    	cmp    0xd0(%rcx),%edx
  484d1b:	0f 83 b0 00 00 00    	jae    0x484dd1
  484d21:	8b 85 5c f4 ff ff    	mov    -0xba4(%rbp),%eax
  484d27:	8b 88 14 02 00 00    	mov    0x214(%rax),%ecx
  484d2d:	8b 55 80             	mov    -0x80(%rbp),%edx
  484d30:	0f b6 04 11          	movzbl (%rcx,%rdx,1),%eax
  484d34:	83 f8 20             	cmp    $0x20,%eax
  484d37:	0f 85 8f 00 00 00    	jne    0x484dcc
  484d3d:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  484d43:	8b 91 14 02 00 00    	mov    0x214(%rcx),%edx
  484d49:	8b 45 80             	mov    -0x80(%rbp),%eax
  484d4c:	0f b6 4c 02 01       	movzbl 0x1(%rdx,%rax,1),%ecx
  484d51:	83 f9 45             	cmp    $0x45,%ecx
  484d54:	75 76                	jne    0x484dcc
  484d56:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  484d5c:	8b 82 14 02 00 00    	mov    0x214(%rdx),%eax
  484d62:	8b 4d 80             	mov    -0x80(%rbp),%ecx
  484d65:	0f b6 54 08 02       	movzbl 0x2(%rax,%rcx,1),%edx
  484d6a:	83 fa 44             	cmp    $0x44,%edx
  484d6d:	75 5d                	jne    0x484dcc
  484d6f:	8b 85 5c f4 ff ff    	mov    -0xba4(%rbp),%eax
  484d75:	8b 88 14 02 00 00    	mov    0x214(%rax),%ecx
  484d7b:	8b 55 80             	mov    -0x80(%rbp),%edx
  484d7e:	0f b6 44 11 03       	movzbl 0x3(%rcx,%rdx,1),%eax
  484d83:	83 f8 43             	cmp    $0x43,%eax
  484d86:	75 44                	jne    0x484dcc
  484d88:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  484d8e:	8b 91 14 02 00 00    	mov    0x214(%rcx),%edx
  484d94:	8b 45 80             	mov    -0x80(%rbp),%eax
  484d97:	0f b6 4c 02 04       	movzbl 0x4(%rdx,%rax,1),%ecx
  484d9c:	83 f9 20             	cmp    $0x20,%ecx
  484d9f:	75 2b                	jne    0x484dcc
  484da1:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  484da7:	8b 82 d0 00 00 00    	mov    0xd0(%rdx),%eax
  484dad:	50                   	push   %rax
  484dae:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  484db4:	8b 91 14 02 00 00    	mov    0x214(%rcx),%edx
  484dba:	52                   	push   %rdx
  484dbb:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  484dc1:	e8 1a 9f ff ff       	call   0x47ece0
  484dc6:	88 85 87 f5 ff ff    	mov    %al,-0xa79(%rbp)
  484dcc:	e9 32 ff ff ff       	jmp    0x484d03
  484dd1:	e9 97 01 00 00       	jmp    0x484f6d
  484dd6:	68 78 29 66 00       	push   $0x662978
  484ddb:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  484de1:	81 c1 80 00 00 00    	add    $0x80,%ecx
  484de7:	e8 c4 ef f8 ff       	call   0x413db0
  484dec:	85 c0                	test   %eax,%eax
  484dee:	75 2a                	jne    0x484e1a
  484df0:	8b 85 5c f4 ff ff    	mov    -0xba4(%rbp),%eax
  484df6:	8b 88 d0 00 00 00    	mov    0xd0(%rax),%ecx
  484dfc:	51                   	push   %rcx
  484dfd:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  484e03:	8b 82 14 02 00 00    	mov    0x214(%rdx),%eax
  484e09:	50                   	push   %rax
  484e0a:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  484e10:	e8 cb 9e ff ff       	call   0x47ece0
  484e15:	e9 53 01 00 00       	jmp    0x484f6d
  484e1a:	68 84 29 66 00       	push   $0x662984
  484e1f:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  484e25:	81 c1 80 00 00 00    	add    $0x80,%ecx
  484e2b:	e8 80 ef f8 ff       	call   0x413db0
  484e30:	85 c0                	test   %eax,%eax
  484e32:	75 05                	jne    0x484e39
  484e34:	e9 34 01 00 00       	jmp    0x484f6d
  484e39:	68 98 29 66 00       	push   $0x662998
  484e3e:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  484e44:	81 c1 80 00 00 00    	add    $0x80,%ecx
  484e4a:	e8 61 ef f8 ff       	call   0x413db0
  484e4f:	85 c0                	test   %eax,%eax
  484e51:	75 05                	jne    0x484e58
  484e53:	e9 15 01 00 00       	jmp    0x484f6d
  484e58:	68 a4 29 66 00       	push   $0x6629a4
  484e5d:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  484e63:	81 c1 80 00 00 00    	add    $0x80,%ecx
  484e69:	e8 42 ef f8 ff       	call   0x413db0
  484e6e:	85 c0                	test   %eax,%eax
  484e70:	75 05                	jne    0x484e77
  484e72:	e9 f6 00 00 00       	jmp    0x484f6d
  484e77:	68 b0 29 66 00       	push   $0x6629b0
  484e7c:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  484e82:	81 c1 80 00 00 00    	add    $0x80,%ecx
  484e88:	e8 23 ef f8 ff       	call   0x413db0
  484e8d:	85 c0                	test   %eax,%eax
  484e8f:	0f 85 d8 00 00 00    	jne    0x484f6d
  484e95:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  484e9b:	8b 91 d0 00 00 00    	mov    0xd0(%rcx),%edx
  484ea1:	52                   	push   %rdx
  484ea2:	8b 85 5c f4 ff ff    	mov    -0xba4(%rbp),%eax
  484ea8:	8b 88 14 02 00 00    	mov    0x214(%rax),%ecx
  484eae:	51                   	push   %rcx
  484eaf:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  484eb5:	e8 d6 8e ff ff       	call   0x47dd90
  484eba:	0f b6 d0             	movzbl %al,%edx
  484ebd:	85 d2                	test   %edx,%edx
  484ebf:	0f 85 a8 00 00 00    	jne    0x484f6d
  484ec5:	6a 40                	push   $0x40
  484ec7:	51                   	push   %rcx
  484ec8:	8b cc                	mov    %esp,%ecx
  484eca:	89 a5 1c f5 ff ff    	mov    %esp,-0xae4(%rbp)
  484ed0:	68 b8 29 66 00       	push   $0x6629b8
  484ed5:	e8 86 fa f8 ff       	call   0x414960
  484eda:	89 85 b4 f3 ff ff    	mov    %eax,-0xc4c(%rbp)
  484ee0:	8b 85 b4 f3 ff ff    	mov    -0xc4c(%rbp),%eax
  484ee6:	89 85 b0 f3 ff ff    	mov    %eax,-0xc50(%rbp)
  484eec:	c6 45 fc 11          	movb   $0x11,-0x4(%rbp)
  484ef0:	51                   	push   %rcx
  484ef1:	8b cc                	mov    %esp,%ecx
  484ef3:	89 a5 18 f5 ff ff    	mov    %esp,-0xae8(%rbp)
  484ef9:	68 c0 29 66 00       	push   $0x6629c0
  484efe:	e8 5d fa f8 ff       	call   0x414960
  484f03:	89 85 ac f3 ff ff    	mov    %eax,-0xc54(%rbp)
  484f09:	8b 8d ac f3 ff ff    	mov    -0xc54(%rbp),%ecx
  484f0f:	89 8d a8 f3 ff ff    	mov    %ecx,-0xc58(%rbp)
  484f15:	c6 45 fc 12          	movb   $0x12,-0x4(%rbp)
  484f19:	51                   	push   %rcx
  484f1a:	8b cc                	mov    %esp,%ecx
  484f1c:	89 a5 14 f5 ff ff    	mov    %esp,-0xaec(%rbp)
  484f22:	68 cc 29 66 00       	push   $0x6629cc
  484f27:	e8 34 fa f8 ff       	call   0x414960
  484f2c:	89 85 a4 f3 ff ff    	mov    %eax,-0xc5c(%rbp)
  484f32:	8b 95 a4 f3 ff ff    	mov    -0xc5c(%rbp),%edx
  484f38:	89 95 a0 f3 ff ff    	mov    %edx,-0xc60(%rbp)
  484f3e:	c6 45 fc 13          	movb   $0x13,-0x4(%rbp)
  484f42:	51                   	push   %rcx
  484f43:	8b cc                	mov    %esp,%ecx
  484f45:	89 a5 10 f5 ff ff    	mov    %esp,-0xaf0(%rbp)
  484f4b:	68 f8 29 66 00       	push   $0x6629f8
  484f50:	e8 0b fa f8 ff       	call   0x414960
  484f55:	89 85 9c f3 ff ff    	mov    %eax,-0xc64(%rbp)
  484f5b:	a0 05 0d 6d 00 50 c6 	movabs 0xfc45c650006d0d05,%al
  484f62:	45 fc 
  484f64:	00 e8                	add    %ch,%al
  484f66:	26 91                	es xchg %eax,%ecx
  484f68:	f8                   	clc
  484f69:	ff 83 c4 18 83 bd    	incl   -0x427ce73c(%rbx)
  484f6f:	28 f7                	sub    %dh,%bh
  484f71:	ff                   	(bad)
  484f72:	ff 00                	incl   (%rax)
  484f74:	0f 8e 4b 01 00 00    	jle    0x4850c5
  484f7a:	68 30 2a 66 00       	push   $0x662a30
  484f7f:	68 fa 03 00 00       	push   $0x3fa
  484f84:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  484f8a:	e8 c4 96 17 00       	call   0x5fe653
  484f8f:	8b c8                	mov    %eax,%ecx
  484f91:	e8 bf 97 17 00       	call   0x5fe755
  484f96:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  484f9c:	c7 81 c8 00 00 00 ff 	movl   $0xff,0xc8(%rcx)
  484fa3:	00 00 00 
  484fa6:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  484fac:	8b 82 10 02 00 00    	mov    0x210(%rdx),%eax
  484fb2:	50                   	push   %rax
  484fb3:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  484fb9:	8b 51 78             	mov    0x78(%rcx),%edx
  484fbc:	52                   	push   %rdx
  484fbd:	68 08 0d 6d 00       	push   $0x6d0d08
  484fc2:	51                   	push   %rcx
  484fc3:	8b cc                	mov    %esp,%ecx
  484fc5:	89 a5 0c f5 ff ff    	mov    %esp,-0xaf4(%rbp)
  484fcb:	68 34 2a 66 00       	push   $0x662a34
  484fd0:	e8 8b f9 f8 ff       	call   0x414960
  484fd5:	89 85 98 f3 ff ff    	mov    %eax,-0xc68(%rbp)
  484fdb:	8b 85 98 f3 ff ff    	mov    -0xc68(%rbp),%eax
  484fe1:	89 85 94 f3 ff ff    	mov    %eax,-0xc6c(%rbp)
  484fe7:	c6 45 fc 14          	movb   $0x14,-0x4(%rbp)
  484feb:	51                   	push   %rcx
  484fec:	8b cc                	mov    %esp,%ecx
  484fee:	89 a5 08 f5 ff ff    	mov    %esp,-0xaf8(%rbp)
  484ff4:	68 48 2a 66 00       	push   $0x662a48
  484ff9:	e8 62 f9 f8 ff       	call   0x414960
  484ffe:	89 85 90 f3 ff ff    	mov    %eax,-0xc70(%rbp)
  485004:	8a 0d 05 0d 6d 00    	mov    0x6d0d05(%rip),%cl        # 0xb55d0f
  48500a:	51                   	push   %rcx
  48500b:	c6 45 fc 00          	movb   $0x0,-0x4(%rbp)
  48500f:	e8 3c cd f7 ff       	call   0x401d50
  485014:	83 c4 18             	add    $0x18,%esp
  485017:	6a 40                	push   $0x40
  485019:	51                   	push   %rcx
  48501a:	8b cc                	mov    %esp,%ecx
  48501c:	89 a5 04 f5 ff ff    	mov    %esp,-0xafc(%rbp)
  485022:	68 60 2a 66 00       	push   $0x662a60
  485027:	e8 34 f9 f8 ff       	call   0x414960
  48502c:	89 85 8c f3 ff ff    	mov    %eax,-0xc74(%rbp)
  485032:	8b 95 8c f3 ff ff    	mov    -0xc74(%rbp),%edx
  485038:	89 95 88 f3 ff ff    	mov    %edx,-0xc78(%rbp)
  48503e:	c6 45 fc 15          	movb   $0x15,-0x4(%rbp)
  485042:	51                   	push   %rcx
  485043:	8b cc                	mov    %esp,%ecx
  485045:	89 a5 00 f5 ff ff    	mov    %esp,-0xb00(%rbp)
  48504b:	68 68 2a 66 00       	push   $0x662a68
  485050:	e8 0b f9 f8 ff       	call   0x414960
  485055:	89 85 84 f3 ff ff    	mov    %eax,-0xc7c(%rbp)
  48505b:	8b 85 84 f3 ff ff    	mov    -0xc7c(%rbp),%eax
  485061:	89 85 80 f3 ff ff    	mov    %eax,-0xc80(%rbp)
  485067:	c6 45 fc 16          	movb   $0x16,-0x4(%rbp)
  48506b:	51                   	push   %rcx
  48506c:	8b cc                	mov    %esp,%ecx
  48506e:	89 a5 fc f4 ff ff    	mov    %esp,-0xb04(%rbp)
  485074:	68 74 2a 66 00       	push   $0x662a74
  485079:	e8 e2 f8 f8 ff       	call   0x414960
  48507e:	89 85 7c f3 ff ff    	mov    %eax,-0xc84(%rbp)
  485084:	8b 8d 7c f3 ff ff    	mov    -0xc84(%rbp),%ecx
  48508a:	89 8d 78 f3 ff ff    	mov    %ecx,-0xc88(%rbp)
  485090:	c6 45 fc 17          	movb   $0x17,-0x4(%rbp)
  485094:	51                   	push   %rcx
  485095:	8b cc                	mov    %esp,%ecx
  485097:	89 a5 f8 f4 ff ff    	mov    %esp,-0xb08(%rbp)
  48509d:	68 88 2a 66 00       	push   $0x662a88
  4850a2:	e8 b9 f8 f8 ff       	call   0x414960
  4850a7:	89 85 74 f3 ff ff    	mov    %eax,-0xc8c(%rbp)
  4850ad:	8a 15 05 0d 6d 00    	mov    0x6d0d05(%rip),%dl        # 0xb55db8
  4850b3:	52                   	push   %rdx
  4850b4:	c6 45 fc 00          	movb   $0x0,-0x4(%rbp)
  4850b8:	e8 d3 8f f8 ff       	call   0x40e090
  4850bd:	83 c4 18             	add    $0x18,%esp
  4850c0:	e9 19 01 00 00       	jmp    0x4851de
  4850c5:	8b 85 5c f4 ff ff    	mov    -0xba4(%rbp),%eax
  4850cb:	8b 88 10 02 00 00    	mov    0x210(%rax),%ecx
  4850d1:	51                   	push   %rcx
  4850d2:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  4850d8:	8b 42 78             	mov    0x78(%rdx),%eax
  4850db:	50                   	push   %rax
  4850dc:	68 08 0d 6d 00       	push   $0x6d0d08
  4850e1:	51                   	push   %rcx
  4850e2:	8b cc                	mov    %esp,%ecx
  4850e4:	89 a5 f4 f4 ff ff    	mov    %esp,-0xb0c(%rbp)
  4850ea:	68 9c 2a 66 00       	push   $0x662a9c
  4850ef:	e8 6c f8 f8 ff       	call   0x414960
  4850f4:	89 85 70 f3 ff ff    	mov    %eax,-0xc90(%rbp)
  4850fa:	8b 8d 70 f3 ff ff    	mov    -0xc90(%rbp),%ecx
  485100:	89 8d 6c f3 ff ff    	mov    %ecx,-0xc94(%rbp)
  485106:	c6 45 fc 18          	movb   $0x18,-0x4(%rbp)
  48510a:	51                   	push   %rcx
  48510b:	8b cc                	mov    %esp,%ecx
  48510d:	89 a5 f0 f4 ff ff    	mov    %esp,-0xb10(%rbp)
  485113:	68 cc 2a 66 00       	push   $0x662acc
  485118:	e8 43 f8 f8 ff       	call   0x414960
  48511d:	89 85 68 f3 ff ff    	mov    %eax,-0xc98(%rbp)
  485123:	8a 15 05 0d 6d 00    	mov    0x6d0d05(%rip),%dl        # 0xb55e2e
  485129:	52                   	push   %rdx
  48512a:	c6 45 fc 00          	movb   $0x0,-0x4(%rbp)
  48512e:	e8 1d cc f7 ff       	call   0x401d50
  485133:	83 c4 18             	add    $0x18,%esp
  485136:	6a 40                	push   $0x40
  485138:	51                   	push   %rcx
  485139:	8b cc                	mov    %esp,%ecx
  48513b:	89 a5 ec f4 ff ff    	mov    %esp,-0xb14(%rbp)
  485141:	68 04 2b 66 00       	push   $0x662b04
  485146:	e8 15 f8 f8 ff       	call   0x414960
  48514b:	89 85 64 f3 ff ff    	mov    %eax,-0xc9c(%rbp)
  485151:	8b 85 64 f3 ff ff    	mov    -0xc9c(%rbp),%eax
  485157:	89 85 60 f3 ff ff    	mov    %eax,-0xca0(%rbp)
  48515d:	c6 45 fc 19          	movb   $0x19,-0x4(%rbp)
  485161:	51                   	push   %rcx
  485162:	8b cc                	mov    %esp,%ecx
  485164:	89 a5 e8 f4 ff ff    	mov    %esp,-0xb18(%rbp)
  48516a:	68 0c 2b 66 00       	push   $0x662b0c
  48516f:	e8 ec f7 f8 ff       	call   0x414960
  485174:	89 85 5c f3 ff ff    	mov    %eax,-0xca4(%rbp)
  48517a:	8b 8d 5c f3 ff ff    	mov    -0xca4(%rbp),%ecx
  485180:	89 8d 58 f3 ff ff    	mov    %ecx,-0xca8(%rbp)
  485186:	c6 45 fc 1a          	movb   $0x1a,-0x4(%rbp)
  48518a:	51                   	push   %rcx
  48518b:	8b cc                	mov    %esp,%ecx
  48518d:	89 a5 e4 f4 ff ff    	mov    %esp,-0xb1c(%rbp)
  485193:	68 18 2b 66 00       	push   $0x662b18
  485198:	e8 c3 f7 f8 ff       	call   0x414960
  48519d:	89 85 54 f3 ff ff    	mov    %eax,-0xcac(%rbp)
  4851a3:	8b 95 54 f3 ff ff    	mov    -0xcac(%rbp),%edx
  4851a9:	89 95 50 f3 ff ff    	mov    %edx,-0xcb0(%rbp)
  4851af:	c6 45 fc 1b          	movb   $0x1b,-0x4(%rbp)
  4851b3:	51                   	push   %rcx
  4851b4:	8b cc                	mov    %esp,%ecx
  4851b6:	89 a5 e0 f4 ff ff    	mov    %esp,-0xb20(%rbp)
  4851bc:	68 44 2b 66 00       	push   $0x662b44
  4851c1:	e8 9a f7 f8 ff       	call   0x414960
  4851c6:	89 85 4c f3 ff ff    	mov    %eax,-0xcb4(%rbp)
  4851cc:	a0 05 0d 6d 00 50 c6 	movabs 0xfc45c650006d0d05,%al
  4851d3:	45 fc 
  4851d5:	00 e8                	add    %ch,%al
  4851d7:	b5 8e                	mov    $0x8e,%ch
  4851d9:	f8                   	clc
  4851da:	ff 83 c4 18 e9 1e    	incl   0x1ee918c4(%rbx)
  4851e0:	09 00                	or     %eax,(%rax)
  4851e2:	00 68 7c             	add    %ch,0x7c(%rax)
  4851e5:	2b 66 00             	sub    0x0(%rsi),%esp
  4851e8:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  4851ee:	81 c1 80 00 00 00    	add    $0x80,%ecx
  4851f4:	e8 b7 eb f8 ff       	call   0x413db0
  4851f9:	85 c0                	test   %eax,%eax
  4851fb:	75 29                	jne    0x485226
  4851fd:	c6 85 b0 f9 ff ff c3 	movb   $0xc3,-0x650(%rbp)
  485204:	c6 85 b1 f9 ff ff 01 	movb   $0x1,-0x64f(%rbp)
  48520b:	8d 8d 3b fa ff ff    	lea    -0x5c5(%rbp),%ecx
  485211:	51                   	push   %rcx
  485212:	6a 02                	push   $0x2
  485214:	8d 95 b0 f9 ff ff    	lea    -0x650(%rbp),%edx
  48521a:	52                   	push   %rdx
  48521b:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  485221:	e8 ca 1a 00 00       	call   0x486cf0
  485226:	6a 36                	push   $0x36
  485228:	6a 38                	push   $0x38
  48522a:	8d 85 14 fe ff ff    	lea    -0x1ec(%rbp),%eax
  485230:	50                   	push   %rax
  485231:	8d 8d 4c fe ff ff    	lea    -0x1b4(%rbp),%ecx
  485237:	51                   	push   %rcx
  485238:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  48523e:	8b 82 20 02 00 00    	mov    0x220(%rdx),%eax
  485244:	50                   	push   %rax
  485245:	8d 8d 2c f7 ff ff    	lea    -0x8d4(%rbp),%ecx
  48524b:	51                   	push   %rcx
  48524c:	8d 95 ec f5 ff ff    	lea    -0xa14(%rbp),%edx
  485252:	52                   	push   %rdx
  485253:	e8 a8 cb f7 ff       	call   0x401e00
  485258:	83 c4 1c             	add    $0x1c,%esp
  48525b:	85 c0                	test   %eax,%eax
  48525d:	75 17                	jne    0x485276
  48525f:	c7 45 fc ff ff ff ff 	movl   $0xffffffff,-0x4(%rbp)
  485266:	8d 8d 28 f8 ff ff    	lea    -0x7d8(%rbp),%ecx
  48526c:	e8 af c0 f7 ff       	call   0x401320
  485271:	e9 41 09 00 00       	jmp    0x485bb7
  485276:	6a 0a                	push   $0xa
  485278:	6a 10                	push   $0x10
  48527a:	8d 85 1c f7 ff ff    	lea    -0x8e4(%rbp),%eax
  485280:	50                   	push   %rax
  485281:	8d 8d dc f5 ff ff    	lea    -0xa24(%rbp),%ecx
  485287:	51                   	push   %rcx
  485288:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  48528e:	8b 82 20 02 00 00    	mov    0x220(%rdx),%eax
  485294:	50                   	push   %rax
  485295:	8d 8d 2c f7 ff ff    	lea    -0x8d4(%rbp),%ecx
  48529b:	51                   	push   %rcx
  48529c:	8d 95 ec f5 ff ff    	lea    -0xa14(%rbp),%edx
  4852a2:	52                   	push   %rdx
  4852a3:	e8 58 cb f7 ff       	call   0x401e00
  4852a8:	83 c4 1c             	add    $0x1c,%esp
  4852ab:	85 c0                	test   %eax,%eax
  4852ad:	75 17                	jne    0x4852c6
  4852af:	c7 45 fc ff ff ff ff 	movl   $0xffffffff,-0x4(%rbp)
  4852b6:	8d 8d 28 f8 ff ff    	lea    -0x7d8(%rbp),%ecx
  4852bc:	e8 5f c0 f7 ff       	call   0x401320
  4852c1:	e9 f1 08 00 00       	jmp    0x485bb7
  4852c6:	8d 85 3b fa ff ff    	lea    -0x5c5(%rbp),%eax
  4852cc:	50                   	push   %rax
  4852cd:	6a 36                	push   $0x36
  4852cf:	8d 8d 14 fe ff ff    	lea    -0x1ec(%rbp),%ecx
  4852d5:	51                   	push   %rcx
  4852d6:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  4852dc:	e8 0f 1a 00 00       	call   0x486cf0
  4852e1:	89 85 28 f7 ff ff    	mov    %eax,-0x8d8(%rbp)
  4852e7:	8d 95 3b fa ff ff    	lea    -0x5c5(%rbp),%edx
  4852ed:	52                   	push   %rdx
  4852ee:	6a 0a                	push   $0xa
  4852f0:	8d 85 1c f7 ff ff    	lea    -0x8e4(%rbp),%eax
  4852f6:	50                   	push   %rax
  4852f7:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  4852fd:	e8 ee 19 00 00       	call   0x486cf0
  485302:	03 85 28 f7 ff ff    	add    -0x8d8(%rbp),%eax
  485308:	89 85 28 f7 ff ff    	mov    %eax,-0x8d8(%rbp)
  48530e:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  485314:	8b 91 08 01 00 00    	mov    0x108(%rcx),%edx
  48531a:	81 e2 00 00 00 f0    	and    $0xf0000000,%edx
  485320:	75 5e                	jne    0x485380
  485322:	8b 85 5c f4 ff ff    	mov    -0xba4(%rbp),%eax
  485328:	83 b8 08 01 00 00 00 	cmpl   $0x0,0x108(%rax)
  48532f:	74 4f                	je     0x485380
  485331:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  485337:	83 b9 0c 01 00 00 00 	cmpl   $0x0,0x10c(%rcx)
  48533e:	74 40                	je     0x485380
  485340:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  485346:	8b 82 08 01 00 00    	mov    0x108(%rdx),%eax
  48534c:	89 45 80             	mov    %eax,-0x80(%rbp)
  48534f:	eb 09                	jmp    0x48535a
  485351:	8b 4d 80             	mov    -0x80(%rbp),%ecx
  485354:	83 c1 01             	add    $0x1,%ecx
  485357:	89 4d 80             	mov    %ecx,-0x80(%rbp)
  48535a:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  485360:	8b 45 80             	mov    -0x80(%rbp),%eax
  485363:	3b 82 0c 01 00 00    	cmp    0x10c(%rdx),%eax
  485369:	73 15                	jae    0x485380
  48536b:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  485371:	8b 91 14 02 00 00    	mov    0x214(%rcx),%edx
  485377:	8b 45 80             	mov    -0x80(%rbp),%eax
  48537a:	c6 04 02 00          	movb   $0x0,(%rdx,%rax,1)
  48537e:	eb d1                	jmp    0x485351
  485380:	83 bd 28 f7 ff ff 00 	cmpl   $0x0,-0x8d8(%rbp)
  485387:	0f 8e 4b 01 00 00    	jle    0x4854d8
  48538d:	68 88 2b 66 00       	push   $0x662b88
  485392:	68 fa 03 00 00       	push   $0x3fa
  485397:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  48539d:	e8 b1 92 17 00       	call   0x5fe653
  4853a2:	8b c8                	mov    %eax,%ecx
  4853a4:	e8 ac 93 17 00       	call   0x5fe755
  4853a9:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  4853af:	c7 81 c8 00 00 00 ff 	movl   $0xff,0xc8(%rcx)
  4853b6:	00 00 00 
  4853b9:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  4853bf:	8b 82 10 02 00 00    	mov    0x210(%rdx),%eax
  4853c5:	50                   	push   %rax
  4853c6:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  4853cc:	8b 51 78             	mov    0x78(%rcx),%edx
  4853cf:	52                   	push   %rdx
  4853d0:	68 08 0d 6d 00       	push   $0x6d0d08
  4853d5:	51                   	push   %rcx
  4853d6:	8b cc                	mov    %esp,%ecx
  4853d8:	89 a5 dc f4 ff ff    	mov    %esp,-0xb24(%rbp)
  4853de:	68 8c 2b 66 00       	push   $0x662b8c
  4853e3:	e8 78 f5 f8 ff       	call   0x414960
  4853e8:	89 85 48 f3 ff ff    	mov    %eax,-0xcb8(%rbp)
  4853ee:	8b 85 48 f3 ff ff    	mov    -0xcb8(%rbp),%eax
  4853f4:	89 85 44 f3 ff ff    	mov    %eax,-0xcbc(%rbp)
  4853fa:	c6 45 fc 1c          	movb   $0x1c,-0x4(%rbp)
  4853fe:	51                   	push   %rcx
  4853ff:	8b cc                	mov    %esp,%ecx
  485401:	89 a5 d8 f4 ff ff    	mov    %esp,-0xb28(%rbp)
  485407:	68 a0 2b 66 00       	push   $0x662ba0
  48540c:	e8 4f f5 f8 ff       	call   0x414960
  485411:	89 85 40 f3 ff ff    	mov    %eax,-0xcc0(%rbp)
  485417:	8a 0d 05 0d 6d 00    	mov    0x6d0d05(%rip),%cl        # 0xb56122
  48541d:	51                   	push   %rcx
  48541e:	c6 45 fc 00          	movb   $0x0,-0x4(%rbp)
  485422:	e8 29 c9 f7 ff       	call   0x401d50
  485427:	83 c4 18             	add    $0x18,%esp
  48542a:	6a 40                	push   $0x40
  48542c:	51                   	push   %rcx
  48542d:	8b cc                	mov    %esp,%ecx
  48542f:	89 a5 d4 f4 ff ff    	mov    %esp,-0xb2c(%rbp)
  485435:	68 b8 2b 66 00       	push   $0x662bb8
  48543a:	e8 21 f5 f8 ff       	call   0x414960
  48543f:	89 85 3c f3 ff ff    	mov    %eax,-0xcc4(%rbp)
  485445:	8b 95 3c f3 ff ff    	mov    -0xcc4(%rbp),%edx
  48544b:	89 95 38 f3 ff ff    	mov    %edx,-0xcc8(%rbp)
  485451:	c6 45 fc 1d          	movb   $0x1d,-0x4(%rbp)
  485455:	51                   	push   %rcx
  485456:	8b cc                	mov    %esp,%ecx
  485458:	89 a5 d0 f4 ff ff    	mov    %esp,-0xb30(%rbp)
  48545e:	68 c0 2b 66 00       	push   $0x662bc0
  485463:	e8 f8 f4 f8 ff       	call   0x414960
  485468:	89 85 34 f3 ff ff    	mov    %eax,-0xccc(%rbp)
  48546e:	8b 85 34 f3 ff ff    	mov    -0xccc(%rbp),%eax
  485474:	89 85 30 f3 ff ff    	mov    %eax,-0xcd0(%rbp)
  48547a:	c6 45 fc 1e          	movb   $0x1e,-0x4(%rbp)
  48547e:	51                   	push   %rcx
  48547f:	8b cc                	mov    %esp,%ecx
  485481:	89 a5 cc f4 ff ff    	mov    %esp,-0xb34(%rbp)
  485487:	68 cc 2b 66 00       	push   $0x662bcc
  48548c:	e8 cf f4 f8 ff       	call   0x414960
  485491:	89 85 2c f3 ff ff    	mov    %eax,-0xcd4(%rbp)
  485497:	8b 8d 2c f3 ff ff    	mov    -0xcd4(%rbp),%ecx
  48549d:	89 8d 28 f3 ff ff    	mov    %ecx,-0xcd8(%rbp)
  4854a3:	c6 45 fc 1f          	movb   $0x1f,-0x4(%rbp)
  4854a7:	51                   	push   %rcx
  4854a8:	8b cc                	mov    %esp,%ecx
  4854aa:	89 a5 c8 f4 ff ff    	mov    %esp,-0xb38(%rbp)
  4854b0:	68 e0 2b 66 00       	push   $0x662be0
  4854b5:	e8 a6 f4 f8 ff       	call   0x414960
  4854ba:	89 85 24 f3 ff ff    	mov    %eax,-0xcdc(%rbp)
  4854c0:	8a 15 05 0d 6d 00    	mov    0x6d0d05(%rip),%dl        # 0xb561cb
  4854c6:	52                   	push   %rdx
  4854c7:	c6 45 fc 00          	movb   $0x0,-0x4(%rbp)
  4854cb:	e8 c0 8b f8 ff       	call   0x40e090
  4854d0:	83 c4 18             	add    $0x18,%esp
  4854d3:	e9 19 01 00 00       	jmp    0x4855f1
  4854d8:	8b 85 5c f4 ff ff    	mov    -0xba4(%rbp),%eax
  4854de:	8b 88 10 02 00 00    	mov    0x210(%rax),%ecx
  4854e4:	51                   	push   %rcx
  4854e5:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  4854eb:	8b 42 78             	mov    0x78(%rdx),%eax
  4854ee:	50                   	push   %rax
  4854ef:	68 08 0d 6d 00       	push   $0x6d0d08
  4854f4:	51                   	push   %rcx
  4854f5:	8b cc                	mov    %esp,%ecx
  4854f7:	89 a5 c4 f4 ff ff    	mov    %esp,-0xb3c(%rbp)
  4854fd:	68 f4 2b 66 00       	push   $0x662bf4
  485502:	e8 59 f4 f8 ff       	call   0x414960
  485507:	89 85 20 f3 ff ff    	mov    %eax,-0xce0(%rbp)
  48550d:	8b 8d 20 f3 ff ff    	mov    -0xce0(%rbp),%ecx
  485513:	89 8d 1c f3 ff ff    	mov    %ecx,-0xce4(%rbp)
  485519:	c6 45 fc 20          	movb   $0x20,-0x4(%rbp)
  48551d:	51                   	push   %rcx
  48551e:	8b cc                	mov    %esp,%ecx
  485520:	89 a5 c0 f4 ff ff    	mov    %esp,-0xb40(%rbp)
  485526:	68 24 2c 66 00       	push   $0x662c24
  48552b:	e8 30 f4 f8 ff       	call   0x414960
  485530:	89 85 18 f3 ff ff    	mov    %eax,-0xce8(%rbp)
  485536:	8a 15 05 0d 6d 00    	mov    0x6d0d05(%rip),%dl        # 0xb56241
  48553c:	52                   	push   %rdx
  48553d:	c6 45 fc 00          	movb   $0x0,-0x4(%rbp)
  485541:	e8 0a c8 f7 ff       	call   0x401d50
  485546:	83 c4 18             	add    $0x18,%esp
  485549:	6a 40                	push   $0x40
  48554b:	51                   	push   %rcx
  48554c:	8b cc                	mov    %esp,%ecx
  48554e:	89 a5 bc f4 ff ff    	mov    %esp,-0xb44(%rbp)
  485554:	68 5c 2c 66 00       	push   $0x662c5c
  485559:	e8 02 f4 f8 ff       	call   0x414960
  48555e:	89 85 14 f3 ff ff    	mov    %eax,-0xcec(%rbp)
  485564:	8b 85 14 f3 ff ff    	mov    -0xcec(%rbp),%eax
  48556a:	89 85 10 f3 ff ff    	mov    %eax,-0xcf0(%rbp)
  485570:	c6 45 fc 21          	movb   $0x21,-0x4(%rbp)
  485574:	51                   	push   %rcx
  485575:	8b cc                	mov    %esp,%ecx
  485577:	89 a5 b8 f4 ff ff    	mov    %esp,-0xb48(%rbp)
  48557d:	68 64 2c 66 00       	push   $0x662c64
  485582:	e8 d9 f3 f8 ff       	call   0x414960
  485587:	89 85 0c f3 ff ff    	mov    %eax,-0xcf4(%rbp)
  48558d:	8b 8d 0c f3 ff ff    	mov    -0xcf4(%rbp),%ecx
  485593:	89 8d 08 f3 ff ff    	mov    %ecx,-0xcf8(%rbp)
  485599:	c6 45 fc 22          	movb   $0x22,-0x4(%rbp)
  48559d:	51                   	push   %rcx
  48559e:	8b cc                	mov    %esp,%ecx
  4855a0:	89 a5 b4 f4 ff ff    	mov    %esp,-0xb4c(%rbp)
  4855a6:	68 70 2c 66 00       	push   $0x662c70
  4855ab:	e8 b0 f3 f8 ff       	call   0x414960
  4855b0:	89 85 04 f3 ff ff    	mov    %eax,-0xcfc(%rbp)
  4855b6:	8b 95 04 f3 ff ff    	mov    -0xcfc(%rbp),%edx
  4855bc:	89 95 00 f3 ff ff    	mov    %edx,-0xd00(%rbp)
  4855c2:	c6 45 fc 23          	movb   $0x23,-0x4(%rbp)
  4855c6:	51                   	push   %rcx
  4855c7:	8b cc                	mov    %esp,%ecx
  4855c9:	89 a5 b0 f4 ff ff    	mov    %esp,-0xb50(%rbp)
  4855cf:	68 9c 2c 66 00       	push   $0x662c9c
  4855d4:	e8 87 f3 f8 ff       	call   0x414960
  4855d9:	89 85 fc f2 ff ff    	mov    %eax,-0xd04(%rbp)
  4855df:	a0 05 0d 6d 00 50 c6 	movabs 0xfc45c650006d0d05,%al
  4855e6:	45 fc 
  4855e8:	00 e8                	add    %ch,%al
  4855ea:	a2 8a f8 ff 83 c4 18 	movabs %al,0xbe918c483fff88a
  4855f1:	e9 0b 
  4855f3:	05 00 00 8d 8d       	add    $0x8d8d0000,%eax
  4855f8:	b0 f9                	mov    $0xf9,%al
  4855fa:	ff                   	(bad)
  4855fb:	ff 51 8b             	call   *-0x75(%rcx)
  4855fe:	95                   	xchg   %eax,%ebp
  4855ff:	5c                   	pop    %rsp
  485600:	f4                   	hlt
  485601:	ff                   	(bad)
  485602:	ff 81 c2 54 02 00    	incl   0x254c2(%rcx)
  485608:	00 51 8b             	add    %dl,-0x75(%rcx)
  48560b:	cc                   	int3
  48560c:	89 a5 ac f4 ff ff    	mov    %esp,-0xb54(%rbp)
  485612:	52                   	push   %rdx
  485613:	e8 28 f3 f8 ff       	call   0x414940
  485618:	89 85 f8 f2 ff ff    	mov    %eax,-0xd08(%rbp)
  48561e:	e8 2d b6 f8 ff       	call   0x410c50
  485623:	83 c4 08             	add    $0x8,%esp
  485626:	88 85 f7 f2 ff ff    	mov    %al,-0xd09(%rbp)
  48562c:	0f b6 85 f7 f2 ff ff 	movzbl -0xd09(%rbp),%eax
  485633:	85 c0                	test   %eax,%eax
  485635:	75 17                	jne    0x48564e
  485637:	c7 45 fc ff ff ff ff 	movl   $0xffffffff,-0x4(%rbp)
  48563e:	8d 8d 28 f8 ff ff    	lea    -0x7d8(%rbp),%ecx
  485644:	e8 d7 bc f7 ff       	call   0x401320
  485649:	e9 69 05 00 00       	jmp    0x485bb7
  48564e:	c6 85 3b fa ff ff 00 	movb   $0x0,-0x5c5(%rbp)
  485655:	8d 8d 3b fa ff ff    	lea    -0x5c5(%rbp),%ecx
  48565b:	51                   	push   %rcx
  48565c:	6a 02                	push   $0x2
  48565e:	8d 95 b0 f9 ff ff    	lea    -0x650(%rbp),%edx
  485664:	52                   	push   %rdx
  485665:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  48566b:	e8 80 16 00 00       	call   0x486cf0
  485670:	89 85 28 f7 ff ff    	mov    %eax,-0x8d8(%rbp)
  485676:	8b 85 5c f4 ff ff    	mov    -0xba4(%rbp),%eax
  48567c:	05 54 02 00 00       	add    $0x254,%eax
  485681:	50                   	push   %rax
  485682:	68 d4 2c 66 00       	push   $0x662cd4
  485687:	8d 8d a8 f4 ff ff    	lea    -0xb58(%rbp),%ecx
  48568d:	51                   	push   %rcx
  48568e:	e8 ed ec f8 ff       	call   0x414380
  485693:	83 c4 0c             	add    $0xc,%esp
  485696:	89 85 f0 f2 ff ff    	mov    %eax,-0xd10(%rbp)
  48569c:	8b 95 f0 f2 ff ff    	mov    -0xd10(%rbp),%edx
  4856a2:	89 95 ec f2 ff ff    	mov    %edx,-0xd14(%rbp)
  4856a8:	c6 45 fc 24          	movb   $0x24,-0x4(%rbp)
  4856ac:	8b 85 ec f2 ff ff    	mov    -0xd14(%rbp),%eax
  4856b2:	50                   	push   %rax
  4856b3:	8d 8d 28 f8 ff ff    	lea    -0x7d8(%rbp),%ecx
  4856b9:	e8 22 f3 f8 ff       	call   0x4149e0
  4856be:	c6 45 fc 00          	movb   $0x0,-0x4(%rbp)
  4856c2:	8d 8d a8 f4 ff ff    	lea    -0xb58(%rbp),%ecx
  4856c8:	e8 53 bc f7 ff       	call   0x401320
  4856cd:	83 bd 28 f7 ff ff 00 	cmpl   $0x0,-0x8d8(%rbp)
  4856d4:	0f 8e 64 01 00 00    	jle    0x48583e
  4856da:	0f b6 8d 3b fa ff ff 	movzbl -0x5c5(%rbp),%ecx
  4856e1:	85 c9                	test   %ecx,%ecx
  4856e3:	0f 84 55 01 00 00    	je     0x48583e
  4856e9:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  4856ef:	8b 82 10 02 00 00    	mov    0x210(%rdx),%eax
  4856f5:	50                   	push   %rax
  4856f6:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  4856fc:	8b 51 78             	mov    0x78(%rcx),%edx
  4856ff:	52                   	push   %rdx
  485700:	68 08 0d 6d 00       	push   $0x6d0d08
  485705:	51                   	push   %rcx
  485706:	8b c4                	mov    %esp,%eax
  485708:	89 a5 a4 f4 ff ff    	mov    %esp,-0xb5c(%rbp)
  48570e:	68 d8 2c 66 00       	push   $0x662cd8
  485713:	8d 8d 28 f8 ff ff    	lea    -0x7d8(%rbp),%ecx
  485719:	51                   	push   %rcx
  48571a:	50                   	push   %rax
  48571b:	e8 b0 eb f8 ff       	call   0x4142d0
  485720:	83 c4 0c             	add    $0xc,%esp
  485723:	89 85 e8 f2 ff ff    	mov    %eax,-0xd18(%rbp)
  485729:	8b 95 e8 f2 ff ff    	mov    -0xd18(%rbp),%edx
  48572f:	89 95 e4 f2 ff ff    	mov    %edx,-0xd1c(%rbp)
  485735:	c6 45 fc 25          	movb   $0x25,-0x4(%rbp)
  485739:	51                   	push   %rcx
  48573a:	8b c4                	mov    %esp,%eax
  48573c:	89 a5 a0 f4 ff ff    	mov    %esp,-0xb60(%rbp)
  485742:	68 e4 2c 66 00       	push   $0x662ce4
  485747:	8d 8d 28 f8 ff ff    	lea    -0x7d8(%rbp),%ecx
  48574d:	51                   	push   %rcx
  48574e:	50                   	push   %rax
  48574f:	e8 7c eb f8 ff       	call   0x4142d0
  485754:	83 c4 0c             	add    $0xc,%esp
  485757:	89 85 e0 f2 ff ff    	mov    %eax,-0xd20(%rbp)
  48575d:	8a 15 05 0d 6d 00    	mov    0x6d0d05(%rip),%dl        # 0xb56468
  485763:	52                   	push   %rdx
  485764:	c6 45 fc 00          	movb   $0x0,-0x4(%rbp)
  485768:	e8 e3 c5 f7 ff       	call   0x401d50
  48576d:	83 c4 18             	add    $0x18,%esp
  485770:	6a 40                	push   $0x40
  485772:	51                   	push   %rcx
  485773:	8b cc                	mov    %esp,%ecx
  485775:	89 a5 9c f4 ff ff    	mov    %esp,-0xb64(%rbp)
  48577b:	68 f0 2c 66 00       	push   $0x662cf0
  485780:	e8 db f1 f8 ff       	call   0x414960
  485785:	89 85 dc f2 ff ff    	mov    %eax,-0xd24(%rbp)
  48578b:	8b 85 dc f2 ff ff    	mov    -0xd24(%rbp),%eax
  485791:	89 85 d8 f2 ff ff    	mov    %eax,-0xd28(%rbp)
  485797:	c6 45 fc 26          	movb   $0x26,-0x4(%rbp)
  48579b:	51                   	push   %rcx
  48579c:	8b cc                	mov    %esp,%ecx
  48579e:	89 a5 98 f4 ff ff    	mov    %esp,-0xb68(%rbp)
  4857a4:	68 f8 2c 66 00       	push   $0x662cf8
  4857a9:	e8 b2 f1 f8 ff       	call   0x414960
  4857ae:	89 85 d4 f2 ff ff    	mov    %eax,-0xd2c(%rbp)
  4857b4:	8b 8d d4 f2 ff ff    	mov    -0xd2c(%rbp),%ecx
  4857ba:	89 8d d0 f2 ff ff    	mov    %ecx,-0xd30(%rbp)
  4857c0:	c6 45 fc 27          	movb   $0x27,-0x4(%rbp)
  4857c4:	51                   	push   %rcx
  4857c5:	8b d4                	mov    %esp,%edx
  4857c7:	89 a5 94 f4 ff ff    	mov    %esp,-0xb6c(%rbp)
  4857cd:	68 04 2d 66 00       	push   $0x662d04
  4857d2:	8b 85 5c f4 ff ff    	mov    -0xba4(%rbp),%eax
  4857d8:	05 54 02 00 00       	add    $0x254,%eax
  4857dd:	50                   	push   %rax
  4857de:	52                   	push   %rdx
  4857df:	e8 ec ea f8 ff       	call   0x4142d0
  4857e4:	83 c4 0c             	add    $0xc,%esp
  4857e7:	89 85 cc f2 ff ff    	mov    %eax,-0xd34(%rbp)
  4857ed:	8b 8d cc f2 ff ff    	mov    -0xd34(%rbp),%ecx
  4857f3:	89 8d c8 f2 ff ff    	mov    %ecx,-0xd38(%rbp)
  4857f9:	c6 45 fc 28          	movb   $0x28,-0x4(%rbp)
  4857fd:	51                   	push   %rcx
  4857fe:	8b d4                	mov    %esp,%edx
  485800:	89 a5 90 f4 ff ff    	mov    %esp,-0xb70(%rbp)
  485806:	68 10 2d 66 00       	push   $0x662d10
  48580b:	8b 85 5c f4 ff ff    	mov    -0xba4(%rbp),%eax
  485811:	05 54 02 00 00       	add    $0x254,%eax
  485816:	50                   	push   %rax
  485817:	52                   	push   %rdx
  485818:	e8 b3 ea f8 ff       	call   0x4142d0
  48581d:	83 c4 0c             	add    $0xc,%esp
  485820:	89 85 c4 f2 ff ff    	mov    %eax,-0xd3c(%rbp)
  485826:	8a 0d 05 0d 6d 00    	mov    0x6d0d05(%rip),%cl        # 0xb56531
  48582c:	51                   	push   %rcx
  48582d:	c6 45 fc 00          	movb   $0x0,-0x4(%rbp)
  485831:	e8 5a 88 f8 ff       	call   0x40e090
  485836:	83 c4 18             	add    $0x18,%esp
  485839:	e9 c3 02 00 00       	jmp    0x485b01
  48583e:	83 bd 28 f7 ff ff 00 	cmpl   $0x0,-0x8d8(%rbp)
  485845:	0f 8e 65 01 00 00    	jle    0x4859b0
  48584b:	0f b6 95 3b fa ff ff 	movzbl -0x5c5(%rbp),%edx
  485852:	85 d2                	test   %edx,%edx
  485854:	0f 85 56 01 00 00    	jne    0x4859b0
  48585a:	8b 85 5c f4 ff ff    	mov    -0xba4(%rbp),%eax
  485860:	8b 88 10 02 00 00    	mov    0x210(%rax),%ecx
  485866:	51                   	push   %rcx
  485867:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  48586d:	8b 42 78             	mov    0x78(%rdx),%eax
  485870:	50                   	push   %rax
  485871:	68 08 0d 6d 00       	push   $0x6d0d08
  485876:	51                   	push   %rcx
  485877:	8b cc                	mov    %esp,%ecx
  485879:	89 a5 8c f4 ff ff    	mov    %esp,-0xb74(%rbp)
  48587f:	68 1c 2d 66 00       	push   $0x662d1c
  485884:	8d 95 28 f8 ff ff    	lea    -0x7d8(%rbp),%edx
  48588a:	52                   	push   %rdx
  48588b:	51                   	push   %rcx
  48588c:	e8 3f ea f8 ff       	call   0x4142d0
  485891:	83 c4 0c             	add    $0xc,%esp
  485894:	89 85 c0 f2 ff ff    	mov    %eax,-0xd40(%rbp)
  48589a:	8b 85 c0 f2 ff ff    	mov    -0xd40(%rbp),%eax
  4858a0:	89 85 bc f2 ff ff    	mov    %eax,-0xd44(%rbp)
  4858a6:	c6 45 fc 29          	movb   $0x29,-0x4(%rbp)
  4858aa:	51                   	push   %rcx
  4858ab:	8b cc                	mov    %esp,%ecx
  4858ad:	89 a5 88 f4 ff ff    	mov    %esp,-0xb78(%rbp)
  4858b3:	68 30 2d 66 00       	push   $0x662d30
  4858b8:	8d 95 28 f8 ff ff    	lea    -0x7d8(%rbp),%edx
  4858be:	52                   	push   %rdx
  4858bf:	51                   	push   %rcx
  4858c0:	e8 0b ea f8 ff       	call   0x4142d0
  4858c5:	83 c4 0c             	add    $0xc,%esp
  4858c8:	89 85 b8 f2 ff ff    	mov    %eax,-0xd48(%rbp)
  4858ce:	a0 05 0d 6d 00 50 c6 	movabs 0xfc45c650006d0d05,%al
  4858d5:	45 fc 
  4858d7:	00 e8                	add    %ch,%al
  4858d9:	73 c4                	jae    0x48589f
  4858db:	f7 ff                	idiv   %edi
  4858dd:	83 c4 18             	add    $0x18,%esp
  4858e0:	6a 10                	push   $0x10
  4858e2:	51                   	push   %rcx
  4858e3:	8b cc                	mov    %esp,%ecx
  4858e5:	89 a5 84 f4 ff ff    	mov    %esp,-0xb7c(%rbp)
  4858eb:	68 40 2d 66 00       	push   $0x662d40
  4858f0:	e8 6b f0 f8 ff       	call   0x414960
  4858f5:	89 85 b4 f2 ff ff    	mov    %eax,-0xd4c(%rbp)
  4858fb:	8b 8d b4 f2 ff ff    	mov    -0xd4c(%rbp),%ecx
  485901:	89 8d b0 f2 ff ff    	mov    %ecx,-0xd50(%rbp)
  485907:	c6 45 fc 2a          	movb   $0x2a,-0x4(%rbp)
  48590b:	51                   	push   %rcx
  48590c:	8b cc                	mov    %esp,%ecx
  48590e:	89 a5 80 f4 ff ff    	mov    %esp,-0xb80(%rbp)
  485914:	68 48 2d 66 00       	push   $0x662d48
  485919:	e8 42 f0 f8 ff       	call   0x414960
  48591e:	89 85 ac f2 ff ff    	mov    %eax,-0xd54(%rbp)
  485924:	8b 95 ac f2 ff ff    	mov    -0xd54(%rbp),%edx
  48592a:	89 95 a8 f2 ff ff    	mov    %edx,-0xd58(%rbp)
  485930:	c6 45 fc 2b          	movb   $0x2b,-0x4(%rbp)
  485934:	51                   	push   %rcx
  485935:	8b c4                	mov    %esp,%eax
  485937:	89 a5 7c f4 ff ff    	mov    %esp,-0xb84(%rbp)
  48593d:	68 54 2d 66 00       	push   $0x662d54
  485942:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  485948:	81 c1 54 02 00 00    	add    $0x254,%ecx
  48594e:	51                   	push   %rcx
  48594f:	50                   	push   %rax
  485950:	e8 7b e9 f8 ff       	call   0x4142d0
  485955:	83 c4 0c             	add    $0xc,%esp
  485958:	89 85 a4 f2 ff ff    	mov    %eax,-0xd5c(%rbp)
  48595e:	8b 95 a4 f2 ff ff    	mov    -0xd5c(%rbp),%edx
  485964:	89 95 a0 f2 ff ff    	mov    %edx,-0xd60(%rbp)
  48596a:	c6 45 fc 2c          	movb   $0x2c,-0x4(%rbp)
  48596e:	51                   	push   %rcx
  48596f:	8b c4                	mov    %esp,%eax
  485971:	89 a5 78 f4 ff ff    	mov    %esp,-0xb88(%rbp)
  485977:	68 68 2d 66 00       	push   $0x662d68
  48597c:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  485982:	81 c1 54 02 00 00    	add    $0x254,%ecx
  485988:	51                   	push   %rcx
  485989:	50                   	push   %rax
  48598a:	e8 41 e9 f8 ff       	call   0x4142d0
  48598f:	83 c4 0c             	add    $0xc,%esp
  485992:	89 85 9c f2 ff ff    	mov    %eax,-0xd64(%rbp)
  485998:	8a 15 05 0d 6d 00    	mov    0x6d0d05(%rip),%dl        # 0xb566a3
  48599e:	52                   	push   %rdx
  48599f:	c6 45 fc 00          	movb   $0x0,-0x4(%rbp)
  4859a3:	e8 e8 86 f8 ff       	call   0x40e090
  4859a8:	83 c4 18             	add    $0x18,%esp
  4859ab:	e9 51 01 00 00       	jmp    0x485b01
  4859b0:	8b 85 5c f4 ff ff    	mov    -0xba4(%rbp),%eax
  4859b6:	8b 88 10 02 00 00    	mov    0x210(%rax),%ecx
  4859bc:	51                   	push   %rcx
  4859bd:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  4859c3:	8b 42 78             	mov    0x78(%rdx),%eax
  4859c6:	50                   	push   %rax
  4859c7:	68 08 0d 6d 00       	push   $0x6d0d08
  4859cc:	51                   	push   %rcx
  4859cd:	8b cc                	mov    %esp,%ecx
  4859cf:	89 a5 74 f4 ff ff    	mov    %esp,-0xb8c(%rbp)
  4859d5:	68 78 2d 66 00       	push   $0x662d78
  4859da:	8d 95 28 f8 ff ff    	lea    -0x7d8(%rbp),%edx
  4859e0:	52                   	push   %rdx
  4859e1:	51                   	push   %rcx
  4859e2:	e8 e9 e8 f8 ff       	call   0x4142d0
  4859e7:	83 c4 0c             	add    $0xc,%esp
  4859ea:	89 85 98 f2 ff ff    	mov    %eax,-0xd68(%rbp)
  4859f0:	8b 85 98 f2 ff ff    	mov    -0xd68(%rbp),%eax
  4859f6:	89 85 94 f2 ff ff    	mov    %eax,-0xd6c(%rbp)
  4859fc:	c6 45 fc 2d          	movb   $0x2d,-0x4(%rbp)
  485a00:	51                   	push   %rcx
  485a01:	8b cc                	mov    %esp,%ecx
  485a03:	89 a5 70 f4 ff ff    	mov    %esp,-0xb90(%rbp)
  485a09:	68 88 2d 66 00       	push   $0x662d88
  485a0e:	8d 95 28 f8 ff ff    	lea    -0x7d8(%rbp),%edx
  485a14:	52                   	push   %rdx
  485a15:	51                   	push   %rcx
  485a16:	e8 b5 e8 f8 ff       	call   0x4142d0
  485a1b:	83 c4 0c             	add    $0xc,%esp
  485a1e:	89 85 90 f2 ff ff    	mov    %eax,-0xd70(%rbp)
  485a24:	a0 05 0d 6d 00 50 c6 	movabs 0xfc45c650006d0d05,%al
  485a2b:	45 fc 
  485a2d:	00 e8                	add    %ch,%al
  485a2f:	1d c3 f7 ff 83       	sbb    $0x83fff7c3,%eax
  485a34:	c4                   	(bad)
  485a35:	18 6a 10             	sbb    %ch,0x10(%rdx)
  485a38:	51                   	push   %rcx
  485a39:	8b cc                	mov    %esp,%ecx
  485a3b:	89 a5 6c f4 ff ff    	mov    %esp,-0xb94(%rbp)
  485a41:	68 94 2d 66 00       	push   $0x662d94
  485a46:	e8 15 ef f8 ff       	call   0x414960
  485a4b:	89 85 8c f2 ff ff    	mov    %eax,-0xd74(%rbp)
  485a51:	8b 8d 8c f2 ff ff    	mov    -0xd74(%rbp),%ecx
  485a57:	89 8d 88 f2 ff ff    	mov    %ecx,-0xd78(%rbp)
  485a5d:	c6 45 fc 2e          	movb   $0x2e,-0x4(%rbp)
  485a61:	51                   	push   %rcx
  485a62:	8b cc                	mov    %esp,%ecx
  485a64:	89 a5 68 f4 ff ff    	mov    %esp,-0xb98(%rbp)
  485a6a:	68 9c 2d 66 00       	push   $0x662d9c
  485a6f:	e8 ec ee f8 ff       	call   0x414960
  485a74:	89 85 84 f2 ff ff    	mov    %eax,-0xd7c(%rbp)
  485a7a:	8b 95 84 f2 ff ff    	mov    -0xd7c(%rbp),%edx
  485a80:	89 95 80 f2 ff ff    	mov    %edx,-0xd80(%rbp)
  485a86:	c6 45 fc 2f          	movb   $0x2f,-0x4(%rbp)
  485a8a:	51                   	push   %rcx
  485a8b:	8b c4                	mov    %esp,%eax
  485a8d:	89 a5 64 f4 ff ff    	mov    %esp,-0xb9c(%rbp)
  485a93:	68 a8 2d 66 00       	push   $0x662da8
  485a98:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  485a9e:	81 c1 54 02 00 00    	add    $0x254,%ecx
  485aa4:	51                   	push   %rcx
  485aa5:	50                   	push   %rax
  485aa6:	e8 25 e8 f8 ff       	call   0x4142d0
  485aab:	83 c4 0c             	add    $0xc,%esp
  485aae:	89 85 7c f2 ff ff    	mov    %eax,-0xd84(%rbp)
  485ab4:	8b 95 7c f2 ff ff    	mov    -0xd84(%rbp),%edx
  485aba:	89 95 78 f2 ff ff    	mov    %edx,-0xd88(%rbp)
  485ac0:	c6 45 fc 30          	movb   $0x30,-0x4(%rbp)
  485ac4:	51                   	push   %rcx
  485ac5:	8b c4                	mov    %esp,%eax
  485ac7:	89 a5 60 f4 ff ff    	mov    %esp,-0xba0(%rbp)
  485acd:	68 b8 2d 66 00       	push   $0x662db8
  485ad2:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  485ad8:	81 c1 54 02 00 00    	add    $0x254,%ecx
  485ade:	51                   	push   %rcx
  485adf:	50                   	push   %rax
  485ae0:	e8 eb e7 f8 ff       	call   0x4142d0
  485ae5:	83 c4 0c             	add    $0xc,%esp
  485ae8:	89 85 74 f2 ff ff    	mov    %eax,-0xd8c(%rbp)
  485aee:	8a 15 05 0d 6d 00    	mov    0x6d0d05(%rip),%dl        # 0xb567f9
  485af4:	52                   	push   %rdx
  485af5:	c6 45 fc 00          	movb   $0x0,-0x4(%rbp)
  485af9:	e8 92 85 f8 ff       	call   0x40e090
  485afe:	83 c4 18             	add    $0x18,%esp
  485b01:	6a 01                	push   $0x1
  485b03:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  485b09:	e8 b2 a4 fa ff       	call   0x42ffc0
  485b0e:	8b 85 5c f4 ff ff    	mov    -0xba4(%rbp),%eax
  485b14:	0f b7 88 2e 02 00 00 	movzwl 0x22e(%rax),%ecx
  485b1b:	81 f9 01 21 00 00    	cmp    $0x2101,%ecx
  485b21:	75 1b                	jne    0x485b3e
  485b23:	6a 01                	push   $0x1
  485b25:	68 f1 03 00 00       	push   $0x3f1
  485b2a:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  485b30:	e8 1e 8b 17 00       	call   0x5fe653
  485b35:	8b c8                	mov    %eax,%ecx
  485b37:	e8 ef 8c 17 00       	call   0x5fe82b
  485b3c:	eb 19                	jmp    0x485b57
  485b3e:	6a 00                	push   $0x0
  485b40:	68 f1 03 00 00       	push   $0x3f1
  485b45:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  485b4b:	e8 03 8b 17 00       	call   0x5fe653
  485b50:	8b c8                	mov    %eax,%ecx
  485b52:	e8 d4 8c 17 00       	call   0x5fe82b
  485b57:	8b 95 5c f4 ff ff    	mov    -0xba4(%rbp),%edx
  485b5d:	8b 82 20 02 00 00    	mov    0x220(%rdx),%eax
  485b63:	50                   	push   %rax
  485b64:	8a 8d ef f5 ff ff    	mov    -0xa11(%rbp),%cl
  485b6a:	51                   	push   %rcx
  485b6b:	e8 e0 bf f7 ff       	call   0x401b50
  485b70:	83 c4 08             	add    $0x8,%esp
  485b73:	0f b6 d0             	movzbl %al,%edx
  485b76:	85 d2                	test   %edx,%edx
  485b78:	74 2b                	je     0x485ba5
  485b7a:	6a 10                	push   $0x10
  485b7c:	68 c4 2d 66 00       	push   $0x662dc4
  485b81:	68 cc 2d 66 00       	push   $0x662dcc
  485b86:	8b 8d 5c f4 ff ff    	mov    -0xba4(%rbp),%ecx
  485b8c:	e8 e6 47 17 00       	call   0x5fa377
  485b91:	c7 45 fc ff ff ff ff 	movl   $0xffffffff,-0x4(%rbp)
  485b98:	8d 8d 28 f8 ff ff    	lea    -0x7d8(%rbp),%ecx
  485b9e:	e8 7d b7 f7 ff       	call   0x401320
  485ba3:	eb 12                	jmp    0x485bb7
  485ba5:	c7 45 fc ff ff ff ff 	movl   $0xffffffff,-0x4(%rbp)
  485bac:	8d 8d 28 f8 ff ff    	lea    -0x7d8(%rbp),%ecx
  485bb2:	e8 69 b7 f7 ff       	call   0x401320
  485bb7:	8b 4d f4             	mov    -0xc(%rbp),%ecx
  485bba:	64 89 0d 00 00 00 00 	mov    %ecx,%fs:0x0(%rip)        # 0x485bc1
  485bc1:	59                   	pop    %rcx
  485bc2:	8b 4d f0             	mov    -0x10(%rbp),%ecx
  485bc5:	33 cd                	xor    %ebp,%ecx
  485bc7:	e8 c0 3c 19 00       	call   0x61988c
  485bcc:	8b e5                	mov    %ebp,%esp
  485bce:	5d                   	pop    %rbp
  485bcf:	c3                   	ret
  485bd0:	f6 55 48             	notb   0x48(%rbp)
  485bd3:	00 c0                	add    %al,%al
  485bd5:	31 48 00             	xor    %ecx,0x0(%rax)
  485bd8:	85 44 48 00          	test   %eax,0x0(%rax,%rcx,2)
  485bdc:	e3 51                	jrcxz  0x485c2f
  485bde:	48 00 01             	rex.W add %al,(%rcx)
  485be1:	5b                   	pop    %rbx
  485be2:	48 00 27             	rex.W add %spl,(%rdi)
  485be5:	2e 48 00 cc          	cs rex.W add %cl,%spl
  485be9:	cc                   	int3
  485bea:	cc                   	int3
  485beb:	cc                   	int3
  485bec:	cc                   	int3
  485bed:	cc                   	int3
  485bee:	cc                   	int3
  485bef:	cc                   	int3
  485bf0:	55                   	push   %rbp
  485bf1:	8b ec                	mov    %esp,%ebp
  485bf3:	6a ff                	push   $0xffffffffffffffff
  485bf5:	68 e8 ef 63 00       	push   $0x63efe8
  485bfa:	64 a1 00 00 00 00 50 	movabs %fs:0x38ec835000000000,%eax
  485c01:	83 ec 38 
  485c04:	a1 ec 34 6c 00 33 c5 	movabs 0x8d50c533006c34ec,%eax
  485c0b:	50 8d 
  485c0d:	45 f4                	rex.RB hlt
  485c0f:	64 a3 00 00 00 00 89 	movabs %eax,%fs:0x8dbc4d8900000000
  485c16:	4d bc 8d 
  485c19:	4d d0 e8             	rex.WRB shr $1,%r8b
  485c1c:	e0 b6                	loopne 0x485bd4
  485c1e:	f7 ff                	idiv   %edi
  485c20:	c7 45 fc 00 00 00 00 	movl   $0x0,-0x4(%rbp)
  485c27:	8d 4d c4             	lea    -0x3c(%rbp),%ecx
  485c2a:	e8 d1 b6 f7 ff       	call   0x401300
  485c2f:	c6 45 fc 01          	movb   $0x1,-0x4(%rbp)
  485c33:	8d 4d dc             	lea    -0x24(%rbp),%ecx
  485c36:	e8 c5 b6 f7 ff       	call   0x401300
  485c3b:	c6 45 fc 02          	movb   $0x2,-0x4(%rbp)
  485c3f:	8d 4d c8             	lea    -0x38(%rbp),%ecx
  485c42:	e8 b9 b6 f7 ff       	call   0x401300
  485c47:	c6 45 fc 03          	movb   $0x3,-0x4(%rbp)
  485c4b:	8d 4d d4             	lea    -0x2c(%rbp),%ecx
  485c4e:	e8 ad b6 f7 ff       	call   0x401300
  485c53:	c6 45 fc 04          	movb   $0x4,-0x4(%rbp)
  485c57:	8d 4d ec             	lea    -0x14(%rbp),%ecx
  485c5a:	e8 a1 b6 f7 ff       	call   0x401300
  485c5f:	c6 45 fc 05          	movb   $0x5,-0x4(%rbp)
  485c63:	8d 4d cc             	lea    -0x34(%rbp),%ecx
  485c66:	e8 95 b6 f7 ff       	call   0x401300
  485c6b:	c6 45 fc 06          	movb   $0x6,-0x4(%rbp)
  485c6f:	8d 4d d8             	lea    -0x28(%rbp),%ecx
  485c72:	e8 89 b6 f7 ff       	call   0x401300
  485c77:	c6 45 fc 07          	movb   $0x7,-0x4(%rbp)
  485c7b:	8d 4d e0             	lea    -0x20(%rbp),%ecx
  485c7e:	e8 7d b6 f7 ff       	call   0x401300
  485c83:	c6 45 fc 08          	movb   $0x8,-0x4(%rbp)
  485c87:	8d 4d f0             	lea    -0x10(%rbp),%ecx
  485c8a:	e8 71 b6 f7 ff       	call   0x401300
  485c8f:	c6 45 fc 09          	movb   $0x9,-0x4(%rbp)
  485c93:	68 d6 1b 66 00       	push   $0x661bd6
  485c98:	8d 4d dc             	lea    -0x24(%rbp),%ecx
  485c9b:	e8 a0 b6 f7 ff       	call   0x401340
  485ca0:	68 d7 1b 66 00       	push   $0x661bd7
  485ca5:	8d 4d e0             	lea    -0x20(%rbp),%ecx
  485ca8:	e8 93 b6 f7 ff       	call   0x401340
  485cad:	68 f9 1b 66 00       	push   $0x661bf9
  485cb2:	8d 4d f0             	lea    -0x10(%rbp),%ecx
  485cb5:	e8 86 b6 f7 ff       	call   0x401340
  485cba:	68 fa 1b 66 00       	push   $0x661bfa
  485cbf:	8d 4d d4             	lea    -0x2c(%rbp),%ecx
  485cc2:	e8 79 b6 f7 ff       	call   0x401340
  485cc7:	68 fb 1b 66 00       	push   $0x661bfb
  485ccc:	8d 4d ec             	lea    -0x14(%rbp),%ecx
  485ccf:	e8 6c b6 f7 ff       	call   0x401340
  485cd4:	68 1d 1c 66 00       	push   $0x661c1d
  485cd9:	8d 4d cc             	lea    -0x34(%rbp),%ecx
  485cdc:	e8 5f b6 f7 ff       	call   0x401340
  485ce1:	68 1e 1c 66 00       	push   $0x661c1e
  485ce6:	8d 4d d8             	lea    -0x28(%rbp),%ecx
  485ce9:	e8 52 b6 f7 ff       	call   0x401340
  485cee:	68 1f 1c 66 00       	push   $0x661c1f
  485cf3:	8d 4d d0             	lea    -0x30(%rbp),%ecx
  485cf6:	e8 45 b6 f7 ff       	call   0x401340
  485cfb:	c7 45 e8 00 00 00 00 	movl   $0x0,-0x18(%rbp)
  485d02:	c7 45 e4 00 00 00 00 	movl   $0x0,-0x1c(%rbp)
  485d09:	eb 09                	jmp    0x485d14
  485d0b:	8b 45 e4             	mov    -0x1c(%rbp),%eax
  485d0e:	83 c0 01             	add    $0x1,%eax
  485d11:	89 45 e4             	mov    %eax,-0x1c(%rbp)
  485d14:	8b 4d e4             	mov    -0x1c(%rbp),%ecx
  485d17:	3b 4d 0c             	cmp    0xc(%rbp),%ecx
  485d1a:	0f 83 0f 06 00 00    	jae    0x48632f
  485d20:	8b 55 08             	mov    0x8(%rbp),%edx
  485d23:	03 55 e4             	add    -0x1c(%rbp),%edx
  485d26:	0f b6 02             	movzbl (%rdx),%eax
  485d29:	83 f8 2c             	cmp    $0x2c,%eax
  485d2c:	75 48                	jne    0x485d76
  485d2e:	68 41 1c 66 00       	push   $0x661c41
  485d33:	8d 4d dc             	lea    -0x24(%rbp),%ecx
  485d36:	51                   	push   %rcx
  485d37:	e8 14 c0 fc ff       	call   0x451d50
  485d3c:	83 c4 08             	add    $0x8,%esp
  485d3f:	0f b6 d0             	movzbl %al,%edx
  485d42:	85 d2                	test   %edx,%edx
  485d44:	74 30                	je     0x485d76
  485d46:	8d 45 d0             	lea    -0x30(%rbp),%eax
  485d49:	50                   	push   %rax
  485d4a:	8d 4d dc             	lea    -0x24(%rbp),%ecx
  485d4d:	e8 8e ec f8 ff       	call   0x4149e0
  485d52:	68 42 1c 66 00       	push   $0x661c42
  485d57:	8d 4d d0             	lea    -0x30(%rbp),%ecx
  485d5a:	e8 e1 b5 f7 ff       	call   0x401340
  485d5f:	8b 4d e8             	mov    -0x18(%rbp),%ecx
  485d62:	83 c1 01             	add    $0x1,%ecx
  485d65:	89 4d e8             	mov    %ecx,-0x18(%rbp)
  485d68:	8b 55 e4             	mov    -0x1c(%rbp),%edx
  485d6b:	83 c2 01             	add    $0x1,%edx
  485d6e:	89 55 e4             	mov    %edx,-0x1c(%rbp)
  485d71:	e9 a3 05 00 00       	jmp    0x486319
  485d76:	8b 45 08             	mov    0x8(%rbp),%eax
  485d79:	03 45 e4             	add    -0x1c(%rbp),%eax
  485d7c:	0f b6 08             	movzbl (%rax),%ecx
  485d7f:	83 f9 2c             	cmp    $0x2c,%ecx
  485d82:	75 48                	jne    0x485dcc
  485d84:	68 43 1c 66 00       	push   $0x661c43
  485d89:	8d 55 c8             	lea    -0x38(%rbp),%edx
  485d8c:	52                   	push   %rdx
  485d8d:	e8 be bf fc ff       	call   0x451d50
  485d92:	83 c4 08             	add    $0x8,%esp
  485d95:	0f b6 c0             	movzbl %al,%eax
  485d98:	85 c0                	test   %eax,%eax
  485d9a:	74 30                	je     0x485dcc
  485d9c:	8d 4d d0             	lea    -0x30(%rbp),%ecx
  485d9f:	51                   	push   %rcx
  485da0:	8d 4d c8             	lea    -0x38(%rbp),%ecx
  485da3:	e8 38 ec f8 ff       	call   0x4149e0
  485da8:	68 8a 1c 66 00       	push   $0x661c8a
  485dad:	8d 4d d0             	lea    -0x30(%rbp),%ecx
  485db0:	e8 8b b5 f7 ff       	call   0x401340
  485db5:	8b 55 e8             	mov    -0x18(%rbp),%edx
  485db8:	83 c2 01             	add    $0x1,%edx
  485dbb:	89 55 e8             	mov    %edx,-0x18(%rbp)
  485dbe:	8b 45 e4             	mov    -0x1c(%rbp),%eax
  485dc1:	83 c0 01             	add    $0x1,%eax
  485dc4:	89 45 e4             	mov    %eax,-0x1c(%rbp)
  485dc7:	e9 4d 05 00 00       	jmp    0x486319
  485dcc:	8b 4d 08             	mov    0x8(%rbp),%ecx
  485dcf:	03 4d e4             	add    -0x1c(%rbp),%ecx
  485dd2:	0f b6 11             	movzbl (%rcx),%edx
  485dd5:	83 fa 2c             	cmp    $0x2c,%edx
  485dd8:	75 48                	jne    0x485e22
  485dda:	68 8b 1c 66 00       	push   $0x661c8b
  485ddf:	8d 45 e0             	lea    -0x20(%rbp),%eax
  485de2:	50                   	push   %rax
  485de3:	e8 68 bf fc ff       	call   0x451d50
  485de8:	83 c4 08             	add    $0x8,%esp
  485deb:	0f b6 c8             	movzbl %al,%ecx
  485dee:	85 c9                	test   %ecx,%ecx
  485df0:	74 30                	je     0x485e22
  485df2:	8d 55 d0             	lea    -0x30(%rbp),%edx
  485df5:	52                   	push   %rdx
  485df6:	8d 4d e0             	lea    -0x20(%rbp),%ecx
  485df9:	e8 e2 eb f8 ff       	call   0x4149e0
  485dfe:	68 9b 1c 66 00       	push   $0x661c9b
  485e03:	8d 4d d0             	lea    -0x30(%rbp),%ecx
  485e06:	e8 35 b5 f7 ff       	call   0x401340
  485e0b:	8b 45 e8             	mov    -0x18(%rbp),%eax
  485e0e:	83 c0 01             	add    $0x1,%eax
  485e11:	89 45 e8             	mov    %eax,-0x18(%rbp)
  485e14:	8b 4d e4             	mov    -0x1c(%rbp),%ecx
  485e17:	83 c1 01             	add    $0x1,%ecx
  485e1a:	89 4d e4             	mov    %ecx,-0x1c(%rbp)
  485e1d:	e9 f7 04 00 00       	jmp    0x486319
  485e22:	8b 55 08             	mov    0x8(%rbp),%edx
  485e25:	03 55 e4             	add    -0x1c(%rbp),%edx
  485e28:	0f b6 02             	movzbl (%rdx),%eax
  485e2b:	83 f8 2c             	cmp    $0x2c,%eax
  485e2e:	75 48                	jne    0x485e78
  485e30:	68 c2 1c 66 00       	push   $0x661cc2
  485e35:	8d 4d d4             	lea    -0x2c(%rbp),%ecx
  485e38:	51                   	push   %rcx
  485e39:	e8 12 bf fc ff       	call   0x451d50
  485e3e:	83 c4 08             	add    $0x8,%esp
  485e41:	0f b6 d0             	movzbl %al,%edx
  485e44:	85 d2                	test   %edx,%edx
  485e46:	74 30                	je     0x485e78
  485e48:	8d 45 d0             	lea    -0x30(%rbp),%eax
  485e4b:	50                   	push   %rax
  485e4c:	8d 4d d4             	lea    -0x2c(%rbp),%ecx
  485e4f:	e8 8c eb f8 ff       	call   0x4149e0
  485e54:	68 c3 1c 66 00       	push   $0x661cc3
  485e59:	8d 4d d0             	lea    -0x30(%rbp),%ecx
  485e5c:	e8 df b4 f7 ff       	call   0x401340
  485e61:	8b 4d e8             	mov    -0x18(%rbp),%ecx
  485e64:	83 c1 01             	add    $0x1,%ecx
  485e67:	89 4d e8             	mov    %ecx,-0x18(%rbp)
  485e6a:	8b 55 e4             	mov    -0x1c(%rbp),%edx
  485e6d:	83 c2 01             	add    $0x1,%edx
  485e70:	89 55 e4             	mov    %edx,-0x1c(%rbp)
  485e73:	e9 a1 04 00 00       	jmp    0x486319
  485e78:	8b 45 08             	mov    0x8(%rbp),%eax
  485e7b:	03 45 e4             	add    -0x1c(%rbp),%eax
  485e7e:	0f b6 08             	movzbl (%rax),%ecx
  485e81:	83 f9 2c             	cmp    $0x2c,%ecx
  485e84:	75 48                	jne    0x485ece
  485e86:	68 fa 1c 66 00       	push   $0x661cfa
  485e8b:	8d 55 ec             	lea    -0x14(%rbp),%edx
  485e8e:	52                   	push   %rdx
  485e8f:	e8 bc be fc ff       	call   0x451d50
  485e94:	83 c4 08             	add    $0x8,%esp
  485e97:	0f b6 c0             	movzbl %al,%eax
  485e9a:	85 c0                	test   %eax,%eax
  485e9c:	74 30                	je     0x485ece
  485e9e:	8d 4d d0             	lea    -0x30(%rbp),%ecx
  485ea1:	51                   	push   %rcx
  485ea2:	8d 4d ec             	lea    -0x14(%rbp),%ecx
  485ea5:	e8 36 eb f8 ff       	call   0x4149e0
  485eaa:	68 fb 1c 66 00       	push   $0x661cfb
  485eaf:	8d 4d d0             	lea    -0x30(%rbp),%ecx
  485eb2:	e8 89 b4 f7 ff       	call   0x401340
  485eb7:	8b 55 e8             	mov    -0x18(%rbp),%edx
  485eba:	83 c2 01             	add    $0x1,%edx
  485ebd:	89 55 e8             	mov    %edx,-0x18(%rbp)
  485ec0:	8b 45 e4             	mov    -0x1c(%rbp),%eax
  485ec3:	83 c0 01             	add    $0x1,%eax
  485ec6:	89 45 e4             	mov    %eax,-0x1c(%rbp)
  485ec9:	e9 4b 04 00 00       	jmp    0x486319
  485ece:	8b 4d 08             	mov    0x8(%rbp),%ecx
  485ed1:	03 4d e4             	add    -0x1c(%rbp),%ecx
  485ed4:	0f b6 11             	movzbl (%rcx),%edx
  485ed7:	83 fa 2c             	cmp    $0x2c,%edx
  485eda:	75 48                	jne    0x485f24
  485edc:	68 06 1d 66 00       	push   $0x661d06
  485ee1:	8d 45 f0             	lea    -0x10(%rbp),%eax
  485ee4:	50                   	push   %rax
  485ee5:	e8 66 be fc ff       	call   0x451d50
  485eea:	83 c4 08             	add    $0x8,%esp
  485eed:	0f b6 c8             	movzbl %al,%ecx
  485ef0:	85 c9                	test   %ecx,%ecx
  485ef2:	74 30                	je     0x485f24
  485ef4:	8d 55 d0             	lea    -0x30(%rbp),%edx
  485ef7:	52                   	push   %rdx
  485ef8:	8d 4d f0             	lea    -0x10(%rbp),%ecx
  485efb:	e8 e0 ea f8 ff       	call   0x4149e0
  485f00:	68 07 1d 66 00       	push   $0x661d07
  485f05:	8d 4d d0             	lea    -0x30(%rbp),%ecx
  485f08:	e8 33 b4 f7 ff       	call   0x401340
  485f0d:	8b 45 e8             	mov    -0x18(%rbp),%eax
  485f10:	83 c0 01             	add    $0x1,%eax
  485f13:	89 45 e8             	mov    %eax,-0x18(%rbp)
  485f16:	8b 4d e4             	mov    -0x1c(%rbp),%ecx
  485f19:	83 c1 01             	add    $0x1,%ecx
  485f1c:	89 4d e4             	mov    %ecx,-0x1c(%rbp)
  485f1f:	e9 f5 03 00 00       	jmp    0x486319
  485f24:	8b 55 08             	mov    0x8(%rbp),%edx
  485f27:	03 55 e4             	add    -0x1c(%rbp),%edx
  485f2a:	0f b6 02             	movzbl (%rdx),%eax
  485f2d:	83 f8 2c             	cmp    $0x2c,%eax
  485f30:	75 48                	jne    0x485f7a
  485f32:	68 12 1d 66 00       	push   $0x661d12
  485f37:	8d 4d cc             	lea    -0x34(%rbp),%ecx
  485f3a:	51                   	push   %rcx
  485f3b:	e8 10 be fc ff       	call   0x451d50
  485f40:	83 c4 08             	add    $0x8,%esp
  485f43:	0f b6 d0             	movzbl %al,%edx
  485f46:	85 d2                	test   %edx,%edx
  485f48:	74 30                	je     0x485f7a
  485f4a:	8d 45 d0             	lea    -0x30(%rbp),%eax
  485f4d:	50                   	push   %rax
  485f4e:	8d 4d cc             	lea    -0x34(%rbp),%ecx
  485f51:	e8 8a ea f8 ff       	call   0x4149e0
  485f56:	68 13 1d 66 00       	push   $0x661d13
  485f5b:	8d 4d d0             	lea    -0x30(%rbp),%ecx
  485f5e:	e8 dd b3 f7 ff       	call   0x401340
  485f63:	8b 4d e8             	mov    -0x18(%rbp),%ecx
  485f66:	83 c1 01             	add    $0x1,%ecx
  485f69:	89 4d e8             	mov    %ecx,-0x18(%rbp)
  485f6c:	8b 55 e4             	mov    -0x1c(%rbp),%edx
  485f6f:	83 c2 01             	add    $0x1,%edx
  485f72:	89 55 e4             	mov    %edx,-0x1c(%rbp)
  485f75:	e9 9f 03 00 00       	jmp    0x486319
  485f7a:	8b 45 08             	mov    0x8(%rbp),%eax
  485f7d:	03 45 e4             	add    -0x1c(%rbp),%eax
  485f80:	0f b6 08             	movzbl (%rax),%ecx
  485f83:	83 f9 0d             	cmp    $0xd,%ecx
  485f86:	0f 85 8d 03 00 00    	jne    0x486319
  485f8c:	8b 55 08             	mov    0x8(%rbp),%edx
  485f8f:	03 55 e4             	add    -0x1c(%rbp),%edx
  485f92:	0f b6 42 01          	movzbl 0x1(%rdx),%eax
  485f96:	83 f8 0a             	cmp    $0xa,%eax
  485f99:	0f 85 7a 03 00 00    	jne    0x486319
  485f9f:	83 7d e8 04          	cmpl   $0x4,-0x18(%rbp)
  485fa3:	75 1b                	jne    0x485fc0
  485fa5:	8d 4d d0             	lea    -0x30(%rbp),%ecx
  485fa8:	51                   	push   %rcx
  485fa9:	8d 4d ec             	lea    -0x14(%rbp),%ecx
  485fac:	e8 2f ea f8 ff       	call   0x4149e0
  485fb1:	68 16 1d 66 00       	push   $0x661d16
  485fb6:	8d 4d d0             	lea    -0x30(%rbp),%ecx
  485fb9:	e8 82 b3 f7 ff       	call   0x401340
  485fbe:	eb 19                	jmp    0x485fd9
  485fc0:	8d 55 d0             	lea    -0x30(%rbp),%edx
  485fc3:	52                   	push   %rdx
  485fc4:	8d 4d d8             	lea    -0x28(%rbp),%ecx
  485fc7:	e8 14 ea f8 ff       	call   0x4149e0
  485fcc:	68 17 1d 66 00       	push   $0x661d17
  485fd1:	8d 4d d0             	lea    -0x30(%rbp),%ecx
  485fd4:	e8 67 b3 f7 ff       	call   0x401340
  485fd9:	8b 45 e4             	mov    -0x1c(%rbp),%eax
  485fdc:	83 c0 02             	add    $0x2,%eax
  485fdf:	89 45 e4             	mov    %eax,-0x1c(%rbp)
  485fe2:	8d 4d dc             	lea    -0x24(%rbp),%ecx
  485fe5:	e8 d6 b5 f7 ff       	call   0x4015c0
  485fea:	50                   	push   %rax
  485feb:	8b 4d bc             	mov    -0x44(%rbp),%ecx
  485fee:	83 c1 7c             	add    $0x7c,%ecx
  485ff1:	e8 ba dd f8 ff       	call   0x413db0
  485ff6:	85 c0                	test   %eax,%eax
  485ff8:	0f 85 ac 02 00 00    	jne    0x4862aa
  485ffe:	6a 10                	push   $0x10
  486000:	6a 00                	push   $0x0
  486002:	8d 4d e0             	lea    -0x20(%rbp),%ecx
  486005:	e8 b6 b5 f7 ff       	call   0x4015c0
  48600a:	50                   	push   %rax
  48600b:	e8 a6 3b 19 00       	call   0x619bb6
  486010:	83 c4 0c             	add    $0xc,%esp
  486013:	8b 4d bc             	mov    -0x44(%rbp),%ecx
  486016:	89 81 e4 00 00 00    	mov    %eax,0xe4(%rcx)
  48601c:	6a 10                	push   $0x10
  48601e:	6a 00                	push   $0x0
  486020:	8d 4d f0             	lea    -0x10(%rbp),%ecx
  486023:	e8 98 b5 f7 ff       	call   0x4015c0
  486028:	50                   	push   %rax
  486029:	e8 88 3b 19 00       	call   0x619bb6
  48602e:	83 c4 0c             	add    $0xc,%esp
  486031:	8b 55 bc             	mov    -0x44(%rbp),%edx
  486034:	89 82 e8 00 00 00    	mov    %eax,0xe8(%rdx)
  48603a:	6a 10                	push   $0x10
  48603c:	6a 00                	push   $0x0
  48603e:	8d 4d d4             	lea    -0x2c(%rbp),%ecx
  486041:	e8 7a b5 f7 ff       	call   0x4015c0
  486046:	50                   	push   %rax
  486047:	e8 6a 3b 19 00       	call   0x619bb6
  48604c:	83 c4 0c             	add    $0xc,%esp
  48604f:	8b 4d bc             	mov    -0x44(%rbp),%ecx
  486052:	89 81 dc 00 00 00    	mov    %eax,0xdc(%rcx)
  486058:	6a 10                	push   $0x10
  48605a:	6a 00                	push   $0x0
  48605c:	8d 4d cc             	lea    -0x34(%rbp),%ecx
  48605f:	e8 5c b5 f7 ff       	call   0x4015c0
  486064:	50                   	push   %rax
  486065:	e8 4c 3b 19 00       	call   0x619bb6
  48606a:	83 c4 0c             	add    $0xc,%esp
  48606d:	8b 55 bc             	mov    -0x44(%rbp),%edx
  486070:	89 82 e0 00 00 00    	mov    %eax,0xe0(%rdx)
  486076:	6a 10                	push   $0x10
  486078:	6a 00                	push   $0x0
  48607a:	8d 4d ec             	lea    -0x14(%rbp),%ecx
  48607d:	e8 3e b5 f7 ff       	call   0x4015c0
  486082:	50                   	push   %rax
  486083:	e8 2e 3b 19 00       	call   0x619bb6
  486088:	83 c4 0c             	add    $0xc,%esp
  48608b:	8b 4d bc             	mov    -0x44(%rbp),%ecx
  48608e:	89 81 d4 00 00 00    	mov    %eax,0xd4(%rcx)
  486094:	8b 55 bc             	mov    -0x44(%rbp),%edx
  486097:	8b 45 bc             	mov    -0x44(%rbp),%eax
  48609a:	8b 8a d4 00 00 00    	mov    0xd4(%rdx),%ecx
  4860a0:	2b 88 dc 00 00 00    	sub    0xdc(%rax),%ecx
  4860a6:	8b 55 bc             	mov    -0x44(%rbp),%edx
  4860a9:	89 8a d4 00 00 00    	mov    %ecx,0xd4(%rdx)
  4860af:	6a 10                	push   $0x10
  4860b1:	6a 00                	push   $0x0
  4860b3:	8d 4d d8             	lea    -0x28(%rbp),%ecx
  4860b6:	e8 05 b5 f7 ff       	call   0x4015c0
  4860bb:	50                   	push   %rax
  4860bc:	e8 f5 3a 19 00       	call   0x619bb6
  4860c1:	83 c4 0c             	add    $0xc,%esp
  4860c4:	8b 4d bc             	mov    -0x44(%rbp),%ecx
  4860c7:	89 81 d8 00 00 00    	mov    %eax,0xd8(%rcx)
  4860cd:	8b 55 bc             	mov    -0x44(%rbp),%edx
  4860d0:	8b 45 bc             	mov    -0x44(%rbp),%eax
  4860d3:	8b 8a d8 00 00 00    	mov    0xd8(%rdx),%ecx
  4860d9:	2b 88 e0 00 00 00    	sub    0xe0(%rax),%ecx
  4860df:	8b 55 bc             	mov    -0x44(%rbp),%edx
  4860e2:	89 8a d8 00 00 00    	mov    %ecx,0xd8(%rdx)
  4860e8:	68 dc 2d 66 00       	push   $0x662ddc
  4860ed:	8b 4d bc             	mov    -0x44(%rbp),%ecx
  4860f0:	81 c1 88 00 00 00    	add    $0x88,%ecx
  4860f6:	e8 95 dc f8 ff       	call   0x413d90
  4860fb:	68 f8 2d 66 00       	push   $0x662df8
  486100:	8b 4d bc             	mov    -0x44(%rbp),%ecx
  486103:	81 c1 88 00 00 00    	add    $0x88,%ecx
  486109:	e8 82 dc f8 ff       	call   0x413d90
  48610e:	8d 45 d4             	lea    -0x2c(%rbp),%eax
  486111:	50                   	push   %rax
  486112:	8b 4d bc             	mov    -0x44(%rbp),%ecx
  486115:	81 c1 88 00 00 00    	add    $0x88,%ecx
  48611b:	e8 50 dc f8 ff       	call   0x413d70
  486120:	68 08 2e 66 00       	push   $0x662e08
  486125:	8b 4d bc             	mov    -0x44(%rbp),%ecx
  486128:	81 c1 88 00 00 00    	add    $0x88,%ecx
  48612e:	e8 5d dc f8 ff       	call   0x413d90
  486133:	8d 4d ec             	lea    -0x14(%rbp),%ecx
  486136:	51                   	push   %rcx
  486137:	8b 4d bc             	mov    -0x44(%rbp),%ecx
  48613a:	81 c1 88 00 00 00    	add    $0x88,%ecx
  486140:	e8 2b dc f8 ff       	call   0x413d70
  486145:	68 18 2e 66 00       	push   $0x662e18
  48614a:	8b 4d bc             	mov    -0x44(%rbp),%ecx
  48614d:	81 c1 88 00 00 00    	add    $0x88,%ecx
  486153:	e8 38 dc f8 ff       	call   0x413d90
  486158:	8d 55 cc             	lea    -0x34(%rbp),%edx
  48615b:	52                   	push   %rdx
  48615c:	8b 4d bc             	mov    -0x44(%rbp),%ecx
  48615f:	81 c1 88 00 00 00    	add    $0x88,%ecx
  486165:	e8 06 dc f8 ff       	call   0x413d70
  48616a:	68 28 2e 66 00       	push   $0x662e28
  48616f:	8b 4d bc             	mov    -0x44(%rbp),%ecx
  486172:	81 c1 88 00 00 00    	add    $0x88,%ecx
  486178:	e8 13 dc f8 ff       	call   0x413d90
  48617d:	8d 45 d8             	lea    -0x28(%rbp),%eax
  486180:	50                   	push   %rax
  486181:	8b 4d bc             	mov    -0x44(%rbp),%ecx
  486184:	81 c1 88 00 00 00    	add    $0x88,%ecx
  48618a:	e8 e1 db f8 ff       	call   0x413d70
  48618f:	68 38 2e 66 00       	push   $0x662e38
  486194:	8b 4d bc             	mov    -0x44(%rbp),%ecx
  486197:	81 c1 88 00 00 00    	add    $0x88,%ecx
  48619d:	e8 ee db f8 ff       	call   0x413d90
  4861a2:	8d 4d e0             	lea    -0x20(%rbp),%ecx
  4861a5:	51                   	push   %rcx
  4861a6:	8b 4d bc             	mov    -0x44(%rbp),%ecx
  4861a9:	81 c1 88 00 00 00    	add    $0x88,%ecx
  4861af:	e8 bc db f8 ff       	call   0x413d70
  4861b4:	68 48 2e 66 00       	push   $0x662e48
  4861b9:	8b 4d bc             	mov    -0x44(%rbp),%ecx
  4861bc:	81 c1 88 00 00 00    	add    $0x88,%ecx
  4861c2:	e8 c9 db f8 ff       	call   0x413d90
  4861c7:	8d 55 f0             	lea    -0x10(%rbp),%edx
  4861ca:	52                   	push   %rdx
  4861cb:	8b 4d bc             	mov    -0x44(%rbp),%ecx
  4861ce:	81 c1 88 00 00 00    	add    $0x88,%ecx
  4861d4:	e8 97 db f8 ff       	call   0x413d70
  4861d9:	68 58 2e 66 00       	push   $0x662e58
  4861de:	8b 4d bc             	mov    -0x44(%rbp),%ecx
  4861e1:	81 c1 88 00 00 00    	add    $0x88,%ecx
  4861e7:	e8 a4 db f8 ff       	call   0x413d90
  4861ec:	8d 45 c8             	lea    -0x38(%rbp),%eax
  4861ef:	50                   	push   %rax
  4861f0:	8b 4d bc             	mov    -0x44(%rbp),%ecx
  4861f3:	81 c1 88 00 00 00    	add    $0x88,%ecx
  4861f9:	e8 72 db f8 ff       	call   0x413d70
  4861fe:	68 68 2e 66 00       	push   $0x662e68
  486203:	8b 4d bc             	mov    -0x44(%rbp),%ecx
  486206:	81 c1 88 00 00 00    	add    $0x88,%ecx
  48620c:	e8 7f db f8 ff       	call   0x413d90
  486211:	8d 4d dc             	lea    -0x24(%rbp),%ecx
  486214:	51                   	push   %rcx
  486215:	8b 4d bc             	mov    -0x44(%rbp),%ecx
  486218:	81 c1 88 00 00 00    	add    $0x88,%ecx
  48621e:	e8 4d db f8 ff       	call   0x413d70
  486223:	c6 45 c3 01          	movb   $0x1,-0x3d(%rbp)
  486227:	c6 45 fc 08          	movb   $0x8,-0x4(%rbp)
  48622b:	8d 4d f0             	lea    -0x10(%rbp),%ecx
  48622e:	e8 ed b0 f7 ff       	call   0x401320
  486233:	c6 45 fc 07          	movb   $0x7,-0x4(%rbp)
  486237:	8d 4d e0             	lea    -0x20(%rbp),%ecx
  48623a:	e8 e1 b0 f7 ff       	call   0x401320
  48623f:	c6 45 fc 06          	movb   $0x6,-0x4(%rbp)
  486243:	8d 4d d8             	lea    -0x28(%rbp),%ecx
  486246:	e8 d5 b0 f7 ff       	call   0x401320
  48624b:	c6 45 fc 05          	movb   $0x5,-0x4(%rbp)
  48624f:	8d 4d cc             	lea    -0x34(%rbp),%ecx
  486252:	e8 c9 b0 f7 ff       	call   0x401320
  486257:	c6 45 fc 04          	movb   $0x4,-0x4(%rbp)
  48625b:	8d 4d ec             	lea    -0x14(%rbp),%ecx
  48625e:	e8 bd b0 f7 ff       	call   0x401320
  486263:	c6 45 fc 03          	movb   $0x3,-0x4(%rbp)
  486267:	8d 4d d4             	lea    -0x2c(%rbp),%ecx
  48626a:	e8 b1 b0 f7 ff       	call   0x401320
  48626f:	c6 45 fc 02          	movb   $0x2,-0x4(%rbp)
  486273:	8d 4d c8             	lea    -0x38(%rbp),%ecx
  486276:	e8 a5 b0 f7 ff       	call   0x401320
  48627b:	c6 45 fc 01          	movb   $0x1,-0x4(%rbp)
  48627f:	8d 4d dc             	lea    -0x24(%rbp),%ecx
  486282:	e8 99 b0 f7 ff       	call   0x401320
  486287:	c6 45 fc 00          	movb   $0x0,-0x4(%rbp)
  48628b:	8d 4d c4             	lea    -0x3c(%rbp),%ecx
  48628e:	e8 8d b0 f7 ff       	call   0x401320
  486293:	c7 45 fc ff ff ff ff 	movl   $0xffffffff,-0x4(%rbp)
  48629a:	8d 4d d0             	lea    -0x30(%rbp),%ecx
  48629d:	e8 7e b0 f7 ff       	call   0x401320
  4862a2:	8a 45 c3             	mov    -0x3d(%rbp),%al
  4862a5:	e9 07 01 00 00       	jmp    0x4863b1
  4862aa:	68 1a 1d 66 00       	push   $0x661d1a
  4862af:	8d 4d dc             	lea    -0x24(%rbp),%ecx
  4862b2:	e8 89 b0 f7 ff       	call   0x401340
  4862b7:	68 1b 1d 66 00       	push   $0x661d1b
  4862bc:	8d 4d c8             	lea    -0x38(%rbp),%ecx
  4862bf:	e8 7c b0 f7 ff       	call   0x401340
  4862c4:	68 26 1d 66 00       	push   $0x661d26
  4862c9:	8d 4d e0             	lea    -0x20(%rbp),%ecx
  4862cc:	e8 6f b0 f7 ff       	call   0x401340
  4862d1:	68 27 1d 66 00       	push   $0x661d27
  4862d6:	8d 4d f0             	lea    -0x10(%rbp),%ecx
  4862d9:	e8 62 b0 f7 ff       	call   0x401340
  4862de:	68 42 1d 66 00       	push   $0x661d42
  4862e3:	8d 4d d4             	lea    -0x2c(%rbp),%ecx
  4862e6:	e8 55 b0 f7 ff       	call   0x401340
  4862eb:	68 43 1d 66 00       	push   $0x661d43
  4862f0:	8d 4d ec             	lea    -0x14(%rbp),%ecx
  4862f3:	e8 48 b0 f7 ff       	call   0x401340
  4862f8:	68 61 1d 66 00       	push   $0x661d61
  4862fd:	8d 4d cc             	lea    -0x34(%rbp),%ecx
  486300:	e8 3b b0 f7 ff       	call   0x401340
  486305:	68 62 1d 66 00       	push   $0x661d62
  48630a:	8d 4d d8             	lea    -0x28(%rbp),%ecx
  48630d:	e8 2e b0 f7 ff       	call   0x401340
  486312:	c7 45 e8 00 00 00 00 	movl   $0x0,-0x18(%rbp)
  486319:	8b 55 08             	mov    0x8(%rbp),%edx
  48631c:	03 55 e4             	add    -0x1c(%rbp),%edx
  48631f:	8a 02                	mov    (%rdx),%al
  486321:	50                   	push   %rax
  486322:	8d 4d d0             	lea    -0x30(%rbp),%ecx
  486325:	e8 76 71 fe ff       	call   0x46d4a0
  48632a:	e9 dc f9 ff ff       	jmp    0x485d0b
  48632f:	c6 45 c2 00          	movb   $0x0,-0x3e(%rbp)
  486333:	c6 45 fc 08          	movb   $0x8,-0x4(%rbp)
  486337:	8d 4d f0             	lea    -0x10(%rbp),%ecx
  48633a:	e8 e1 af f7 ff       	call   0x401320
  48633f:	c6 45 fc 07          	movb   $0x7,-0x4(%rbp)
  486343:	8d 4d e0             	lea    -0x20(%rbp),%ecx
  486346:	e8 d5 af f7 ff       	call   0x401320
  48634b:	c6 45 fc 06          	movb   $0x6,-0x4(%rbp)
  48634f:	8d 4d d8             	lea    -0x28(%rbp),%ecx
  486352:	e8 c9 af f7 ff       	call   0x401320
  486357:	c6 45 fc 05          	movb   $0x5,-0x4(%rbp)
  48635b:	8d 4d cc             	lea    -0x34(%rbp),%ecx
  48635e:	e8 bd af f7 ff       	call   0x401320
  486363:	c6 45 fc 04          	movb   $0x4,-0x4(%rbp)
  486367:	8d 4d ec             	lea    -0x14(%rbp),%ecx
  48636a:	e8 b1 af f7 ff       	call   0x401320
  48636f:	c6 45 fc 03          	movb   $0x3,-0x4(%rbp)
  486373:	8d 4d d4             	lea    -0x2c(%rbp),%ecx
  486376:	e8 a5 af f7 ff       	call   0x401320
  48637b:	c6 45 fc 02          	movb   $0x2,-0x4(%rbp)
  48637f:	8d 4d c8             	lea    -0x38(%rbp),%ecx
  486382:	e8 99 af f7 ff       	call   0x401320
  486387:	c6 45 fc 01          	movb   $0x1,-0x4(%rbp)
  48638b:	8d 4d dc             	lea    -0x24(%rbp),%ecx
  48638e:	e8 8d af f7 ff       	call   0x401320
  486393:	c6 45 fc 00          	movb   $0x0,-0x4(%rbp)
  486397:	8d 4d c4             	lea    -0x3c(%rbp),%ecx
  48639a:	e8 81 af f7 ff       	call   0x401320
  48639f:	c7 45 fc ff ff ff ff 	movl   $0xffffffff,-0x4(%rbp)
  4863a6:	8d 4d d0             	lea    -0x30(%rbp),%ecx
  4863a9:	e8 72 af f7 ff       	call   0x401320
  4863ae:	8a 45 c2             	mov    -0x3e(%rbp),%al
  4863b1:	8b 4d f4             	mov    -0xc(%rbp),%ecx
  4863b4:	64 89 0d 00 00 00 00 	mov    %ecx,%fs:0x0(%rip)        # 0x4863bb
  4863bb:	59                   	pop    %rcx
  4863bc:	8b e5                	mov    %ebp,%esp
  4863be:	5d                   	pop    %rbp
  4863bf:	c2 08 00             	ret    $0x8
  4863c2:	cc                   	int3
  4863c3:	cc                   	int3
  4863c4:	cc                   	int3
  4863c5:	cc                   	int3
  4863c6:	cc                   	int3
  4863c7:	cc                   	int3
  4863c8:	cc                   	int3
  4863c9:	cc                   	int3
  4863ca:	cc                   	int3
  4863cb:	cc                   	int3
  4863cc:	cc                   	int3
  4863cd:	cc                   	int3
  4863ce:	cc                   	int3
  4863cf:	cc                   	int3
  4863d0:	55                   	push   %rbp
  4863d1:	8b ec                	mov    %esp,%ebp
  4863d3:	6a ff                	push   $0xffffffffffffffff
  4863d5:	68 ec f0 63 00       	push   $0x63f0ec
  4863da:	64 a1 00 00 00 00 50 	movabs %fs:0xa8ec815000000000,%eax
  4863e1:	81 ec a8 
  4863e4:	00 00                	add    %al,(%rax)
  4863e6:	00 a1 ec 34 6c 00    	add    %ah,0x6c34ec(%rcx)
  4863ec:	33 c5                	xor    %ebp,%eax
  4863ee:	50                   	push   %rax
  4863ef:	8d 45 f4             	lea    -0xc(%rbp),%eax
  4863f2:	64 a3 00 00 00 00 89 	movabs %eax,%fs:0xff688d8900000000
  4863f9:	8d 68 ff 
  4863fc:	ff                   	(bad)
  4863fd:	ff 8d 4d 80 e8 fa    	decl   -0x5177fb3(%rbp)
  486403:	ae                   	scas   %es:(%rdi),%al
  486404:	f7 ff                	idiv   %edi
  486406:	c7 45 fc 00 00 00 00 	movl   $0x0,-0x4(%rbp)
  48640d:	6a 68                	push   $0x68
  48640f:	e8 ee 1e 17 00       	call   0x5f8302
  486414:	83 c4 04             	add    $0x4,%esp
  486417:	89 85 78 ff ff ff    	mov    %eax,-0x88(%rbp)
  48641d:	83 bd 78 ff ff ff 00 	cmpl   $0x0,-0x88(%rbp)
  486424:	74 3a                	je     0x486460
  486426:	8b 85 78 ff ff ff    	mov    -0x88(%rbp),%eax
  48642c:	c7 00 19 00 00 00    	movl   $0x19,(%rax)
  486432:	68 20 13 40 00       	push   $0x401320
  486437:	68 00 13 40 00       	push   $0x401300
  48643c:	6a 19                	push   $0x19
  48643e:	6a 04                	push   $0x4
  486440:	8b 8d 78 ff ff ff    	mov    -0x88(%rbp),%ecx
  486446:	83 c1 04             	add    $0x4,%ecx
  486449:	51                   	push   %rcx
  48644a:	e8 b9 59 19 00       	call   0x61be08
  48644f:	8b 95 78 ff ff ff    	mov    -0x88(%rbp),%edx
  486455:	83 c2 04             	add    $0x4,%edx
  486458:	89 95 64 ff ff ff    	mov    %edx,-0x9c(%rbp)
  48645e:	eb 0a                	jmp    0x48646a
  486460:	c7 85 64 ff ff ff 00 	movl   $0x0,-0x9c(%rbp)
  486467:	00 00 00 
  48646a:	8b 85 64 ff ff ff    	mov    -0x9c(%rbp),%eax
  486470:	89 45 e8             	mov    %eax,-0x18(%rbp)
  486473:	68 78 2e 66 00       	push   $0x662e78
  486478:	8d 4d 84             	lea    -0x7c(%rbp),%ecx
  48647b:	e8 e0 e4 f8 ff       	call   0x414960
  486480:	c6 45 fc 01          	movb   $0x1,-0x4(%rbp)
  486484:	68 88 2e 66 00       	push   $0x662e88
  486489:	8d 4d 88             	lea    -0x78(%rbp),%ecx
  48648c:	e8 cf e4 f8 ff       	call   0x414960
  486491:	c6 45 fc 02          	movb   $0x2,-0x4(%rbp)
  486495:	68 98 2e 66 00       	push   $0x662e98
  48649a:	8d 4d 8c             	lea    -0x74(%rbp),%ecx
  48649d:	e8 be e4 f8 ff       	call   0x414960
  4864a2:	c6 45 fc 03          	movb   $0x3,-0x4(%rbp)
  4864a6:	68 a8 2e 66 00       	push   $0x662ea8
  4864ab:	8d 4d 90             	lea    -0x70(%rbp),%ecx
  4864ae:	e8 ad e4 f8 ff       	call   0x414960
  4864b3:	c6 45 fc 04          	movb   $0x4,-0x4(%rbp)
  4864b7:	68 b8 2e 66 00       	push   $0x662eb8
  4864bc:	8d 4d 94             	lea    -0x6c(%rbp),%ecx
  4864bf:	e8 9c e4 f8 ff       	call   0x414960
  4864c4:	c6 45 fc 05          	movb   $0x5,-0x4(%rbp)
  4864c8:	68 c8 2e 66 00       	push   $0x662ec8
  4864cd:	8d 4d 98             	lea    -0x68(%rbp),%ecx
  4864d0:	e8 8b e4 f8 ff       	call   0x414960
  4864d5:	c6 45 fc 06          	movb   $0x6,-0x4(%rbp)
  4864d9:	68 d8 2e 66 00       	push   $0x662ed8
  4864de:	8d 4d 9c             	lea    -0x64(%rbp),%ecx
  4864e1:	e8 7a e4 f8 ff       	call   0x414960
  4864e6:	c6 45 fc 07          	movb   $0x7,-0x4(%rbp)
  4864ea:	68 e8 2e 66 00       	push   $0x662ee8
  4864ef:	8d 4d a0             	lea    -0x60(%rbp),%ecx
  4864f2:	e8 69 e4 f8 ff       	call   0x414960
  4864f7:	c6 45 fc 08          	movb   $0x8,-0x4(%rbp)
  4864fb:	68 f8 2e 66 00       	push   $0x662ef8
  486500:	8d 4d a4             	lea    -0x5c(%rbp),%ecx
  486503:	e8 58 e4 f8 ff       	call   0x414960
  486508:	c6 45 fc 09          	movb   $0x9,-0x4(%rbp)
  48650c:	68 08 2f 66 00       	push   $0x662f08
  486511:	8d 4d a8             	lea    -0x58(%rbp),%ecx
  486514:	e8 47 e4 f8 ff       	call   0x414960
  486519:	c6 45 fc 0a          	movb   $0xa,-0x4(%rbp)
  48651d:	68 18 2f 66 00       	push   $0x662f18
  486522:	8d 4d ac             	lea    -0x54(%rbp),%ecx
  486525:	e8 36 e4 f8 ff       	call   0x414960
  48652a:	c6 45 fc 0b          	movb   $0xb,-0x4(%rbp)
  48652e:	68 28 2f 66 00       	push   $0x662f28
  486533:	8d 4d b0             	lea    -0x50(%rbp),%ecx
  486536:	e8 25 e4 f8 ff       	call   0x414960
  48653b:	c6 45 fc 0c          	movb   $0xc,-0x4(%rbp)
  48653f:	68 38 2f 66 00       	push   $0x662f38
  486544:	8d 4d b4             	lea    -0x4c(%rbp),%ecx
  486547:	e8 14 e4 f8 ff       	call   0x414960
  48654c:	c6 45 fc 0d          	movb   $0xd,-0x4(%rbp)
  486550:	68 48 2f 66 00       	push   $0x662f48
  486555:	8d 4d b8             	lea    -0x48(%rbp),%ecx
  486558:	e8 03 e4 f8 ff       	call   0x414960
  48655d:	c6 45 fc 0e          	movb   $0xe,-0x4(%rbp)
  486561:	68 58 2f 66 00       	push   $0x662f58
  486566:	8d 4d bc             	lea    -0x44(%rbp),%ecx
  486569:	e8 f2 e3 f8 ff       	call   0x414960
  48656e:	c6 45 fc 0f          	movb   $0xf,-0x4(%rbp)
  486572:	68 68 2f 66 00       	push   $0x662f68
  486577:	8d 4d c0             	lea    -0x40(%rbp),%ecx
  48657a:	e8 e1 e3 f8 ff       	call   0x414960
  48657f:	c6 45 fc 10          	movb   $0x10,-0x4(%rbp)
  486583:	68 78 2f 66 00       	push   $0x662f78
  486588:	8d 4d c4             	lea    -0x3c(%rbp),%ecx
  48658b:	e8 d0 e3 f8 ff       	call   0x414960
  486590:	c6 45 fc 11          	movb   $0x11,-0x4(%rbp)
  486594:	68 88 2f 66 00       	push   $0x662f88
  486599:	8d 4d c8             	lea    -0x38(%rbp),%ecx
  48659c:	e8 bf e3 f8 ff       	call   0x414960
  4865a1:	c6 45 fc 12          	movb   $0x12,-0x4(%rbp)
  4865a5:	68 98 2f 66 00       	push   $0x662f98
  4865aa:	8d 4d cc             	lea    -0x34(%rbp),%ecx
  4865ad:	e8 ae e3 f8 ff       	call   0x414960
  4865b2:	c6 45 fc 13          	movb   $0x13,-0x4(%rbp)
  4865b6:	68 a8 2f 66 00       	push   $0x662fa8
  4865bb:	8d 4d d0             	lea    -0x30(%rbp),%ecx
  4865be:	e8 9d e3 f8 ff       	call   0x414960
  4865c3:	c6 45 fc 14          	movb   $0x14,-0x4(%rbp)
  4865c7:	68 b8 2f 66 00       	push   $0x662fb8
  4865cc:	8d 4d d4             	lea    -0x2c(%rbp),%ecx
  4865cf:	e8 8c e3 f8 ff       	call   0x414960
  4865d4:	c6 45 fc 15          	movb   $0x15,-0x4(%rbp)
  4865d8:	68 c8 2f 66 00       	push   $0x662fc8
  4865dd:	8d 4d d8             	lea    -0x28(%rbp),%ecx
  4865e0:	e8 7b e3 f8 ff       	call   0x414960
  4865e5:	c6 45 fc 16          	movb   $0x16,-0x4(%rbp)
  4865e9:	68 d8 2f 66 00       	push   $0x662fd8
  4865ee:	8d 4d dc             	lea    -0x24(%rbp),%ecx
  4865f1:	e8 6a e3 f8 ff       	call   0x414960
  4865f6:	c6 45 fc 17          	movb   $0x17,-0x4(%rbp)
  4865fa:	68 e8 2f 66 00       	push   $0x662fe8
  4865ff:	8d 4d e0             	lea    -0x20(%rbp),%ecx
  486602:	e8 59 e3 f8 ff       	call   0x414960
  486607:	c6 45 fc 18          	movb   $0x18,-0x4(%rbp)
  48660b:	8d 4d f0             	lea    -0x10(%rbp),%ecx
  48660e:	51                   	push   %rcx
  48660f:	8b 95 68 ff ff ff    	mov    -0x98(%rbp),%edx
  486615:	83 c2 7c             	add    $0x7c,%edx
  486618:	51                   	push   %rcx
  486619:	8b cc                	mov    %esp,%ecx
  48661b:	89 a5 74 ff ff ff    	mov    %esp,-0x8c(%rbp)
  486621:	52                   	push   %rdx
  486622:	e8 19 e3 f8 ff       	call   0x414940
  486627:	89 85 60 ff ff ff    	mov    %eax,-0xa0(%rbp)
  48662d:	8b 45 e8             	mov    -0x18(%rbp),%eax
  486630:	50                   	push   %rax
  486631:	8b 4d 0c             	mov    0xc(%rbp),%ecx
  486634:	51                   	push   %rcx
  486635:	8b 55 08             	mov    0x8(%rbp),%edx
  486638:	52                   	push   %rdx
  486639:	e8 f2 c3 f8 ff       	call   0x412a30
  48663e:	83 c4 14             	add    $0x14,%esp
  486641:	89 85 5c ff ff ff    	mov    %eax,-0xa4(%rbp)
  486647:	8b 85 5c ff ff ff    	mov    -0xa4(%rbp),%eax
  48664d:	89 85 7c ff ff ff    	mov    %eax,-0x84(%rbp)
  486653:	83 bd 7c ff ff ff 00 	cmpl   $0x0,-0x84(%rbp)
  48665a:	0f 8e 80 04 00 00    	jle    0x486ae0
  486660:	6a 08                	push   $0x8
  486662:	8b 4d e8             	mov    -0x18(%rbp),%ecx
  486665:	83 c1 08             	add    $0x8,%ecx
  486668:	e8 c3 dd f8 ff       	call   0x414430
  48666d:	0f be c8             	movsbl %al,%ecx
  486670:	83 f9 2d             	cmp    $0x2d,%ecx
  486673:	0f 85 b4 00 00 00    	jne    0x48672d
  486679:	6a 08                	push   $0x8
  48667b:	8d 95 70 ff ff ff    	lea    -0x90(%rbp),%edx
  486681:	52                   	push   %rdx
  486682:	8b 4d e8             	mov    -0x18(%rbp),%ecx
  486685:	83 c1 08             	add    $0x8,%ecx
  486688:	e8 93 da f8 ff       	call   0x414120
  48668d:	89 85 58 ff ff ff    	mov    %eax,-0xa8(%rbp)
  486693:	8b 85 58 ff ff ff    	mov    -0xa8(%rbp),%eax
  486699:	89 85 54 ff ff ff    	mov    %eax,-0xac(%rbp)
  48669f:	c6 45 fc 19          	movb   $0x19,-0x4(%rbp)
  4866a3:	8b 8d 54 ff ff ff    	mov    -0xac(%rbp),%ecx
  4866a9:	51                   	push   %rcx
  4866aa:	8d 4d 80             	lea    -0x80(%rbp),%ecx
  4866ad:	e8 2e e3 f8 ff       	call   0x4149e0
  4866b2:	c6 45 fc 18          	movb   $0x18,-0x4(%rbp)
  4866b6:	8d 8d 70 ff ff ff    	lea    -0x90(%rbp),%ecx
  4866bc:	e8 5f ac f7 ff       	call   0x401320
  4866c1:	6a 10                	push   $0x10
  4866c3:	6a 00                	push   $0x0
  4866c5:	8d 4d 80             	lea    -0x80(%rbp),%ecx
  4866c8:	e8 f3 ae f7 ff       	call   0x4015c0
  4866cd:	50                   	push   %rax
  4866ce:	e8 e3 34 19 00       	call   0x619bb6
  4866d3:	83 c4 0c             	add    $0xc,%esp
  4866d6:	8b 95 68 ff ff ff    	mov    -0x98(%rbp),%edx
  4866dc:	89 82 f0 00 00 00    	mov    %eax,0xf0(%rdx)
  4866e2:	6a 08                	push   $0x8
  4866e4:	8d 85 6c ff ff ff    	lea    -0x94(%rbp),%eax
  4866ea:	50                   	push   %rax
  4866eb:	8b 4d e8             	mov    -0x18(%rbp),%ecx
  4866ee:	83 c1 08             	add    $0x8,%ecx
  4866f1:	e8 aa da f8 ff       	call   0x4141a0
  4866f6:	89 85 50 ff ff ff    	mov    %eax,-0xb0(%rbp)
  4866fc:	8b 8d 50 ff ff ff    	mov    -0xb0(%rbp),%ecx
  486702:	89 8d 4c ff ff ff    	mov    %ecx,-0xb4(%rbp)
  486708:	c6 45 fc 1a          	movb   $0x1a,-0x4(%rbp)
  48670c:	8b 95 4c ff ff ff    	mov    -0xb4(%rbp),%edx
  486712:	52                   	push   %rdx
  486713:	8b 4d e8             	mov    -0x18(%rbp),%ecx
  486716:	83 c1 08             	add    $0x8,%ecx
  486719:	e8 c2 e2 f8 ff       	call   0x4149e0
  48671e:	c6 45 fc 18          	movb   $0x18,-0x4(%rbp)
  486722:	8d 8d 6c ff ff ff    	lea    -0x94(%rbp),%ecx
  486728:	e8 f3 ab f7 ff       	call   0x401320
  48672d:	6a 10                	push   $0x10
  48672f:	6a 00                	push   $0x0
  486731:	8b 4d e8             	mov    -0x18(%rbp),%ecx
  486734:	83 c1 08             	add    $0x8,%ecx
  486737:	e8 84 ae f7 ff       	call   0x4015c0
  48673c:	50                   	push   %rax
  48673d:	e8 74 34 19 00       	call   0x619bb6
  486742:	83 c4 0c             	add    $0xc,%esp
  486745:	8b 8d 68 ff ff ff    	mov    -0x98(%rbp),%ecx
  48674b:	89 81 e4 00 00 00    	mov    %eax,0xe4(%rcx)
  486751:	6a 10                	push   $0x10
  486753:	6a 00                	push   $0x0
  486755:	8b 4d e8             	mov    -0x18(%rbp),%ecx
  486758:	83 c1 0c             	add    $0xc,%ecx
  48675b:	e8 60 ae f7 ff       	call   0x4015c0
  486760:	50                   	push   %rax
  486761:	e8 50 34 19 00       	call   0x619bb6
  486766:	83 c4 0c             	add    $0xc,%esp
  486769:	8b 95 68 ff ff ff    	mov    -0x98(%rbp),%edx
  48676f:	89 82 dc 00 00 00    	mov    %eax,0xdc(%rdx)
  486775:	6a 10                	push   $0x10
  486777:	6a 00                	push   $0x0
  486779:	8b 4d e8             	mov    -0x18(%rbp),%ecx
  48677c:	83 c1 10             	add    $0x10,%ecx
  48677f:	e8 3c ae f7 ff       	call   0x4015c0
  486784:	50                   	push   %rax
  486785:	e8 2c 34 19 00       	call   0x619bb6
  48678a:	83 c4 0c             	add    $0xc,%esp
  48678d:	8b 8d 68 ff ff ff    	mov    -0x98(%rbp),%ecx
  486793:	89 81 d4 00 00 00    	mov    %eax,0xd4(%rcx)
  486799:	8b 95 68 ff ff ff    	mov    -0x98(%rbp),%edx
  48679f:	8b 85 68 ff ff ff    	mov    -0x98(%rbp),%eax
  4867a5:	8b 8a d4 00 00 00    	mov    0xd4(%rdx),%ecx
  4867ab:	2b 88 dc 00 00 00    	sub    0xdc(%rax),%ecx
  4867b1:	8b 95 68 ff ff ff    	mov    -0x98(%rbp),%edx
  4867b7:	89 8a d4 00 00 00    	mov    %ecx,0xd4(%rdx)
  4867bd:	6a 10                	push   $0x10
  4867bf:	6a 00                	push   $0x0
  4867c1:	8b 4d e8             	mov    -0x18(%rbp),%ecx
  4867c4:	83 c1 14             	add    $0x14,%ecx
  4867c7:	e8 f4 ad f7 ff       	call   0x4015c0
  4867cc:	50                   	push   %rax
  4867cd:	e8 e4 33 19 00       	call   0x619bb6
  4867d2:	83 c4 0c             	add    $0xc,%esp
  4867d5:	8b 8d 68 ff ff ff    	mov    -0x98(%rbp),%ecx
  4867db:	89 81 e8 00 00 00    	mov    %eax,0xe8(%rcx)
  4867e1:	6a 10                	push   $0x10
  4867e3:	6a 00                	push   $0x0
  4867e5:	8b 4d e8             	mov    -0x18(%rbp),%ecx
  4867e8:	83 c1 18             	add    $0x18,%ecx
  4867eb:	e8 d0 ad f7 ff       	call   0x4015c0
  4867f0:	50                   	push   %rax
  4867f1:	e8 c0 33 19 00       	call   0x619bb6
  4867f6:	83 c4 0c             	add    $0xc,%esp
  4867f9:	8b 95 68 ff ff ff    	mov    -0x98(%rbp),%edx
  4867ff:	89 82 e0 00 00 00    	mov    %eax,0xe0(%rdx)
  486805:	6a 10                	push   $0x10
  486807:	6a 00                	push   $0x0
  486809:	8b 4d e8             	mov    -0x18(%rbp),%ecx
  48680c:	83 c1 1c             	add    $0x1c,%ecx
  48680f:	e8 ac ad f7 ff       	call   0x4015c0
  486814:	50                   	push   %rax
  486815:	e8 9c 33 19 00       	call   0x619bb6
  48681a:	83 c4 0c             	add    $0xc,%esp
  48681d:	8b 8d 68 ff ff ff    	mov    -0x98(%rbp),%ecx
  486823:	89 81 d8 00 00 00    	mov    %eax,0xd8(%rcx)
  486829:	8b 95 68 ff ff ff    	mov    -0x98(%rbp),%edx
  48682f:	8b 85 68 ff ff ff    	mov    -0x98(%rbp),%eax
  486835:	8b 8a d8 00 00 00    	mov    0xd8(%rdx),%ecx
  48683b:	2b 88 e0 00 00 00    	sub    0xe0(%rax),%ecx
  486841:	8b 95 68 ff ff ff    	mov    -0x98(%rbp),%edx
  486847:	89 8a d8 00 00 00    	mov    %ecx,0xd8(%rdx)
  48684d:	6a 10                	push   $0x10
  48684f:	6a 00                	push   $0x0
  486851:	8b 4d e8             	mov    -0x18(%rbp),%ecx
  486854:	83 c1 20             	add    $0x20,%ecx
  486857:	e8 64 ad f7 ff       	call   0x4015c0
  48685c:	50                   	push   %rax
  48685d:	e8 54 33 19 00       	call   0x619bb6
  486862:	83 c4 0c             	add    $0xc,%esp
  486865:	8b 8d 68 ff ff ff    	mov    -0x98(%rbp),%ecx
  48686b:	89 81 08 01 00 00    	mov    %eax,0x108(%rcx)
  486871:	6a 10                	push   $0x10
  486873:	6a 00                	push   $0x0
  486875:	8b 4d e8             	mov    -0x18(%rbp),%ecx
  486878:	83 c1 24             	add    $0x24,%ecx
  48687b:	e8 40 ad f7 ff       	call   0x4015c0
  486880:	50                   	push   %rax
  486881:	e8 30 33 19 00       	call   0x619bb6
  486886:	83 c4 0c             	add    $0xc,%esp
  486889:	8b 95 68 ff ff ff    	mov    -0x98(%rbp),%edx
  48688f:	89 82 0c 01 00 00    	mov    %eax,0x10c(%rdx)
  486895:	6a 10                	push   $0x10
  486897:	6a 00                	push   $0x0
  486899:	8b 4d e8             	mov    -0x18(%rbp),%ecx
  48689c:	83 c1 28             	add    $0x28,%ecx
  48689f:	e8 1c ad f7 ff       	call   0x4015c0
  4868a4:	50                   	push   %rax
  4868a5:	e8 0c 33 19 00       	call   0x619bb6
  4868aa:	83 c4 0c             	add    $0xc,%esp
  4868ad:	8b 8d 68 ff ff ff    	mov    -0x98(%rbp),%ecx
  4868b3:	89 81 10 01 00 00    	mov    %eax,0x110(%rcx)
  4868b9:	6a 10                	push   $0x10
  4868bb:	6a 00                	push   $0x0
  4868bd:	8b 4d e8             	mov    -0x18(%rbp),%ecx
  4868c0:	83 c1 2c             	add    $0x2c,%ecx
  4868c3:	e8 f8 ac f7 ff       	call   0x4015c0
  4868c8:	50                   	push   %rax
  4868c9:	e8 e8 32 19 00       	call   0x619bb6
  4868ce:	83 c4 0c             	add    $0xc,%esp
  4868d1:	8b 95 68 ff ff ff    	mov    -0x98(%rbp),%edx
  4868d7:	89 82 14 01 00 00    	mov    %eax,0x114(%rdx)
  4868dd:	6a 10                	push   $0x10
  4868df:	6a 00                	push   $0x0
  4868e1:	8b 4d e8             	mov    -0x18(%rbp),%ecx
  4868e4:	83 c1 30             	add    $0x30,%ecx
  4868e7:	e8 d4 ac f7 ff       	call   0x4015c0
  4868ec:	50                   	push   %rax
  4868ed:	e8 c4 32 19 00       	call   0x619bb6
  4868f2:	83 c4 0c             	add    $0xc,%esp
  4868f5:	8b 8d 68 ff ff ff    	mov    -0x98(%rbp),%ecx
  4868fb:	89 81 18 01 00 00    	mov    %eax,0x118(%rcx)
  486901:	6a 10                	push   $0x10
  486903:	6a 00                	push   $0x0
  486905:	8b 4d e8             	mov    -0x18(%rbp),%ecx
  486908:	83 c1 34             	add    $0x34,%ecx
  48690b:	e8 b0 ac f7 ff       	call   0x4015c0
  486910:	50                   	push   %rax
  486911:	e8 a0 32 19 00       	call   0x619bb6
  486916:	83 c4 0c             	add    $0xc,%esp
  486919:	8b 95 68 ff ff ff    	mov    -0x98(%rbp),%edx
  48691f:	89 82 1c 01 00 00    	mov    %eax,0x11c(%rdx)
  486925:	6a 10                	push   $0x10
  486927:	6a 00                	push   $0x0
  486929:	8b 4d e8             	mov    -0x18(%rbp),%ecx
  48692c:	83 c1 38             	add    $0x38,%ecx
  48692f:	e8 8c ac f7 ff       	call   0x4015c0
  486934:	50                   	push   %rax
  486935:	e8 7c 32 19 00       	call   0x619bb6
  48693a:	83 c4 0c             	add    $0xc,%esp
  48693d:	8b 8d 68 ff ff ff    	mov    -0x98(%rbp),%ecx
  486943:	89 81 20 01 00 00    	mov    %eax,0x120(%rcx)
  486949:	6a 10                	push   $0x10
  48694b:	6a 00                	push   $0x0
  48694d:	8b 4d e8             	mov    -0x18(%rbp),%ecx
  486950:	83 c1 3c             	add    $0x3c,%ecx
  486953:	e8 68 ac f7 ff       	call   0x4015c0
  486958:	50                   	push   %rax
  486959:	e8 58 32 19 00       	call   0x619bb6
  48695e:	83 c4 0c             	add    $0xc,%esp
  486961:	8b 95 68 ff ff ff    	mov    -0x98(%rbp),%edx
  486967:	89 82 24 01 00 00    	mov    %eax,0x124(%rdx)
  48696d:	6a 10                	push   $0x10
  48696f:	6a 00                	push   $0x0
  486971:	8b 4d e8             	mov    -0x18(%rbp),%ecx
  486974:	83 c1 40             	add    $0x40,%ecx
  486977:	e8 44 ac f7 ff       	call   0x4015c0
  48697c:	50                   	push   %rax
  48697d:	e8 34 32 19 00       	call   0x619bb6
  486982:	83 c4 0c             	add    $0xc,%esp
  486985:	8b 8d 68 ff ff ff    	mov    -0x98(%rbp),%ecx
  48698b:	89 81 28 01 00 00    	mov    %eax,0x128(%rcx)
  486991:	6a 10                	push   $0x10
  486993:	6a 00                	push   $0x0
  486995:	8b 4d e8             	mov    -0x18(%rbp),%ecx
  486998:	83 c1 44             	add    $0x44,%ecx
  48699b:	e8 20 ac f7 ff       	call   0x4015c0
  4869a0:	50                   	push   %rax
  4869a1:	e8 10 32 19 00       	call   0x619bb6
  4869a6:	83 c4 0c             	add    $0xc,%esp
  4869a9:	8b 95 68 ff ff ff    	mov    -0x98(%rbp),%edx
  4869af:	89 82 2c 01 00 00    	mov    %eax,0x12c(%rdx)
  4869b5:	6a 10                	push   $0x10
  4869b7:	6a 00                	push   $0x0
  4869b9:	8b 4d e8             	mov    -0x18(%rbp),%ecx
  4869bc:	83 c1 48             	add    $0x48,%ecx
  4869bf:	e8 fc ab f7 ff       	call   0x4015c0
  4869c4:	50                   	push   %rax
  4869c5:	e8 ec 31 19 00       	call   0x619bb6
  4869ca:	83 c4 0c             	add    $0xc,%esp
  4869cd:	8b 8d 68 ff ff ff    	mov    -0x98(%rbp),%ecx
  4869d3:	89 81 30 01 00 00    	mov    %eax,0x130(%rcx)
  4869d9:	6a 10                	push   $0x10
  4869db:	6a 00                	push   $0x0
  4869dd:	8b 4d e8             	mov    -0x18(%rbp),%ecx
  4869e0:	83 c1 4c             	add    $0x4c,%ecx
  4869e3:	e8 d8 ab f7 ff       	call   0x4015c0
  4869e8:	50                   	push   %rax
  4869e9:	e8 c8 31 19 00       	call   0x619bb6
  4869ee:	83 c4 0c             	add    $0xc,%esp
  4869f1:	8b 95 68 ff ff ff    	mov    -0x98(%rbp),%edx
  4869f7:	89 82 34 01 00 00    	mov    %eax,0x134(%rdx)
  4869fd:	6a 10                	push   $0x10
  4869ff:	6a 00                	push   $0x0
  486a01:	8b 4d e8             	mov    -0x18(%rbp),%ecx
  486a04:	83 c1 50             	add    $0x50,%ecx
  486a07:	e8 b4 ab f7 ff       	call   0x4015c0
  486a0c:	50                   	push   %rax
  486a0d:	e8 a4 31 19 00       	call   0x619bb6
  486a12:	83 c4 0c             	add    $0xc,%esp
  486a15:	8b 8d 68 ff ff ff    	mov    -0x98(%rbp),%ecx
  486a1b:	89 81 38 01 00 00    	mov    %eax,0x138(%rcx)
  486a21:	6a 10                	push   $0x10
  486a23:	6a 00                	push   $0x0
  486a25:	8b 4d e8             	mov    -0x18(%rbp),%ecx
  486a28:	83 c1 54             	add    $0x54,%ecx
  486a2b:	e8 90 ab f7 ff       	call   0x4015c0
  486a30:	50                   	push   %rax
  486a31:	e8 80 31 19 00       	call   0x619bb6
  486a36:	83 c4 0c             	add    $0xc,%esp
  486a39:	8b 95 68 ff ff ff    	mov    -0x98(%rbp),%edx
  486a3f:	89 82 3c 01 00 00    	mov    %eax,0x13c(%rdx)
  486a45:	6a 10                	push   $0x10
  486a47:	6a 00                	push   $0x0
  486a49:	8b 4d e8             	mov    -0x18(%rbp),%ecx
  486a4c:	83 c1 58             	add    $0x58,%ecx
  486a4f:	e8 6c ab f7 ff       	call   0x4015c0
  486a54:	50                   	push   %rax
  486a55:	e8 5c 31 19 00       	call   0x619bb6
  486a5a:	83 c4 0c             	add    $0xc,%esp
  486a5d:	8b 8d 68 ff ff ff    	mov    -0x98(%rbp),%ecx
  486a63:	89 81 40 01 00 00    	mov    %eax,0x140(%rcx)
  486a69:	6a 10                	push   $0x10
  486a6b:	6a 00                	push   $0x0
  486a6d:	8b 4d e8             	mov    -0x18(%rbp),%ecx
  486a70:	83 c1 5c             	add    $0x5c,%ecx
  486a73:	e8 48 ab f7 ff       	call   0x4015c0
  486a78:	50                   	push   %rax
  486a79:	e8 38 31 19 00       	call   0x619bb6
  486a7e:	83 c4 0c             	add    $0xc,%esp
  486a81:	8b 95 68 ff ff ff    	mov    -0x98(%rbp),%edx
  486a87:	89 82 44 01 00 00    	mov    %eax,0x144(%rdx)
  486a8d:	c7 45 ec 00 00 00 00 	movl   $0x0,-0x14(%rbp)
  486a94:	eb 09                	jmp    0x486a9f
  486a96:	8b 45 ec             	mov    -0x14(%rbp),%eax
  486a99:	83 c0 01             	add    $0x1,%eax
  486a9c:	89 45 ec             	mov    %eax,-0x14(%rbp)
  486a9f:	8b 4d ec             	mov    -0x14(%rbp),%ecx
  486aa2:	3b 8d 7c ff ff ff    	cmp    -0x84(%rbp),%ecx
  486aa8:	7d 36                	jge    0x486ae0
  486aaa:	8b 55 ec             	mov    -0x14(%rbp),%edx
  486aad:	8d 44 95 84          	lea    -0x7c(%rbp,%rdx,4),%eax
  486ab1:	50                   	push   %rax
  486ab2:	8b 8d 68 ff ff ff    	mov    -0x98(%rbp),%ecx
  486ab8:	81 c1 88 00 00 00    	add    $0x88,%ecx
  486abe:	e8 ad d2 f8 ff       	call   0x413d70
  486ac3:	8b 4d ec             	mov    -0x14(%rbp),%ecx
  486ac6:	8b 55 e8             	mov    -0x18(%rbp),%edx
  486ac9:	8d 04 8a             	lea    (%rdx,%rcx,4),%eax
  486acc:	50                   	push   %rax
  486acd:	8b 8d 68 ff ff ff    	mov    -0x98(%rbp),%ecx
  486ad3:	81 c1 88 00 00 00    	add    $0x88,%ecx
  486ad9:	e8 92 d2 f8 ff       	call   0x413d70
  486ade:	eb b6                	jmp    0x486a96
  486ae0:	c6 45 fc 00          	movb   $0x0,-0x4(%rbp)
  486ae4:	68 20 13 40 00       	push   $0x401320
  486ae9:	6a 18                	push   $0x18
  486aeb:	6a 04                	push   $0x4
  486aed:	8d 4d 84             	lea    -0x7c(%rbp),%ecx
  486af0:	51                   	push   %rcx
  486af1:	e8 d5 53 19 00       	call   0x61becb
  486af6:	c7 45 fc ff ff ff ff 	movl   $0xffffffff,-0x4(%rbp)
  486afd:	8d 4d 80             	lea    -0x80(%rbp),%ecx
  486b00:	e8 1b a8 f7 ff       	call   0x401320
  486b05:	8b 4d f4             	mov    -0xc(%rbp),%ecx
  486b08:	64 89 0d 00 00 00 00 	mov    %ecx,%fs:0x0(%rip)        # 0x486b0f
  486b0f:	59                   	pop    %rcx
  486b10:	8b e5                	mov    %ebp,%esp
  486b12:	5d                   	pop    %rbp
  486b13:	c2 08 00             	ret    $0x8
  486b16:	cc                   	int3
  486b17:	cc                   	int3
  486b18:	cc                   	int3
  486b19:	cc                   	int3
  486b1a:	cc                   	int3
  486b1b:	cc                   	int3
  486b1c:	cc                   	int3
  486b1d:	cc                   	int3
  486b1e:	cc                   	int3
  486b1f:	cc                   	int3
  486b20:	55                   	push   %rbp
  486b21:	8b ec                	mov    %esp,%ebp
  486b23:	6a ff                	push   $0xffffffffffffffff
  486b25:	68 15 f1 63 00       	push   $0x63f115
  486b2a:	64 a1 00 00 00 00 50 	movabs %fs:0x64ec815000000000,%eax
  486b31:	81 ec 64 
  486b34:	01 00                	add    %eax,(%rax)
  486b36:	00 a1 ec 34 6c 00    	add    %ah,0x6c34ec(%rcx)
  486b3c:	33 c5                	xor    %ebp,%eax
  486b3e:	89 45 ec             	mov    %eax,-0x14(%rbp)
  486b41:	50                   	push   %rax
  486b42:	8d 45 f4             	lea    -0xc(%rbp),%eax
  486b45:	64 a3 00 00 00 00 89 	movabs %eax,%fs:0xfe908d8900000000
  486b4c:	8d 90 fe 
  486b4f:	ff                   	(bad)
  486b50:	ff c7                	inc    %edi
  486b52:	85 9c fe ff ff ff ff 	test   %ebx,-0x1(%rsi,%rdi,8)
  486b59:	ff                   	(bad)
  486b5a:	ff c7                	inc    %edi
  486b5c:	85 a0 fe ff ff 00    	test   %esp,0xfffffe(%rax)
  486b62:	00 00                	add    %al,(%rax)
  486b64:	00 c7                	add    %al,%bh
  486b66:	45                   	rex.RB
  486b67:	f0 00 00             	lock add %al,(%rax)
  486b6a:	00 00                	add    %al,(%rax)
  486b6c:	8d 8d a4 fe ff ff    	lea    -0x15c(%rbp),%ecx
  486b72:	e8 89 a7 f7 ff       	call   0x401300
  486b77:	c7 45 fc 00 00 00 00 	movl   $0x0,-0x4(%rbp)
  486b7e:	68 f8 2f 66 00       	push   $0x662ff8
  486b83:	8b 4d 08             	mov    0x8(%rbp),%ecx
  486b86:	e8 05 d2 f8 ff       	call   0x413d90
  486b8b:	8b 45 08             	mov    0x8(%rbp),%eax
  486b8e:	50                   	push   %rax
  486b8f:	8d 8d a4 fe ff ff    	lea    -0x15c(%rbp),%ecx
  486b95:	e8 46 de f8 ff       	call   0x4149e0
  486b9a:	8d 8d a4 fe ff ff    	lea    -0x15c(%rbp),%ecx
  486ba0:	e8 1b aa f7 ff       	call   0x4015c0
  486ba5:	89 85 a8 fe ff ff    	mov    %eax,-0x158(%rbp)
  486bab:	8d 8d ac fe ff ff    	lea    -0x154(%rbp),%ecx
  486bb1:	51                   	push   %rcx
  486bb2:	8b 95 a8 fe ff ff    	mov    -0x158(%rbp),%edx
  486bb8:	52                   	push   %rdx
  486bb9:	ff 15 b4 22 65 00    	call   *0x6522b4(%rip)        # 0xad8e73
  486bbf:	89 85 9c fe ff ff    	mov    %eax,-0x164(%rbp)
  486bc5:	83 bd 9c fe ff ff ff 	cmpl   $0xffffffff,-0x164(%rbp)
  486bcc:	75 29                	jne    0x486bf7
  486bce:	8b 85 a0 fe ff ff    	mov    -0x160(%rbp),%eax
  486bd4:	89 85 98 fe ff ff    	mov    %eax,-0x168(%rbp)
  486bda:	c7 45 fc ff ff ff ff 	movl   $0xffffffff,-0x4(%rbp)
  486be1:	8d 8d a4 fe ff ff    	lea    -0x15c(%rbp),%ecx
  486be7:	e8 34 a7 f7 ff       	call   0x401320
  486bec:	8b 85 98 fe ff ff    	mov    -0x168(%rbp),%eax
  486bf2:	e9 dc 00 00 00       	jmp    0x486cd3
  486bf7:	68 63 1d 66 00       	push   $0x661d63
  486bfc:	8b 4d 0c             	mov    0xc(%rbp),%ecx
  486bff:	e8 3c a7 f7 ff       	call   0x401340
  486c04:	8b 8d ac fe ff ff    	mov    -0x154(%rbp),%ecx
  486c0a:	83 e1 10             	and    $0x10,%ecx
  486c0d:	75 52                	jne    0x486c61
  486c0f:	8d 95 d8 fe ff ff    	lea    -0x128(%rbp),%edx
  486c15:	52                   	push   %rdx
  486c16:	68 fc 2f 66 00       	push   $0x662ffc
  486c1b:	8d 85 a4 fe ff ff    	lea    -0x15c(%rbp),%eax
  486c21:	50                   	push   %rax
  486c22:	e8 79 ad f7 ff       	call   0x4019a0
  486c27:	83 c4 0c             	add    $0xc,%esp
  486c2a:	8d 8d a4 fe ff ff    	lea    -0x15c(%rbp),%ecx
  486c30:	51                   	push   %rcx
  486c31:	8b 4d 0c             	mov    0xc(%rbp),%ecx
  486c34:	e8 37 d1 f8 ff       	call   0x413d70
  486c39:	68 00 30 66 00       	push   $0x663000
  486c3e:	8d 8d a4 fe ff ff    	lea    -0x15c(%rbp),%ecx
  486c44:	e8 f7 a6 f7 ff       	call   0x401340
  486c49:	8d 95 a4 fe ff ff    	lea    -0x15c(%rbp),%edx
  486c4f:	52                   	push   %rdx
  486c50:	8b 4d 0c             	mov    0xc(%rbp),%ecx
  486c53:	e8 18 d1 f8 ff       	call   0x413d70
  486c58:	8b 45 f0             	mov    -0x10(%rbp),%eax
  486c5b:	83 c0 01             	add    $0x1,%eax
  486c5e:	89 45 f0             	mov    %eax,-0x10(%rbp)
  486c61:	8d 8d ac fe ff ff    	lea    -0x154(%rbp),%ecx
  486c67:	51                   	push   %rcx
  486c68:	8b 95 9c fe ff ff    	mov    -0x164(%rbp),%edx
  486c6e:	52                   	push   %rdx
  486c6f:	ff 15 b8 22 65 00    	call   *0x6522b8(%rip)        # 0xad8f2d
  486c75:	85 c0                	test   %eax,%eax
  486c77:	75 8b                	jne    0x486c04
  486c79:	ff 15 7c 23 65 00    	call   *0x65237c(%rip)        # 0xad8ffb
  486c7f:	89 85 a0 fe ff ff    	mov    %eax,-0x160(%rbp)
  486c85:	83 bd a0 fe ff ff 12 	cmpl   $0x12,-0x160(%rbp)
  486c8c:	74 17                	je     0x486ca5
  486c8e:	6a 00                	push   $0x0
  486c90:	68 04 30 66 00       	push   $0x663004
  486c95:	68 0c 30 66 00       	push   $0x66300c
  486c9a:	8b 8d 90 fe ff ff    	mov    -0x170(%rbp),%ecx
  486ca0:	e8 d2 36 17 00       	call   0x5fa377
  486ca5:	8b 85 9c fe ff ff    	mov    -0x164(%rbp),%eax
  486cab:	50                   	push   %rax
  486cac:	ff 15 bc 22 65 00    	call   *0x6522bc(%rip)        # 0xad8f6e
  486cb2:	8b 4d f0             	mov    -0x10(%rbp),%ecx
  486cb5:	89 8d 94 fe ff ff    	mov    %ecx,-0x16c(%rbp)
  486cbb:	c7 45 fc ff ff ff ff 	movl   $0xffffffff,-0x4(%rbp)
  486cc2:	8d 8d a4 fe ff ff    	lea    -0x15c(%rbp),%ecx
  486cc8:	e8 53 a6 f7 ff       	call   0x401320
  486ccd:	8b 85 94 fe ff ff    	mov    -0x16c(%rbp),%eax
  486cd3:	8b 4d f4             	mov    -0xc(%rbp),%ecx
  486cd6:	64 89 0d 00 00 00 00 	mov    %ecx,%fs:0x0(%rip)        # 0x486cdd
  486cdd:	59                   	pop    %rcx
  486cde:	8b 4d ec             	mov    -0x14(%rbp),%ecx
  486ce1:	33 cd                	xor    %ebp,%ecx
  486ce3:	e8 a4 2b 19 00       	call   0x61988c
  486ce8:	8b e5                	mov    %ebp,%esp
  486cea:	5d                   	pop    %rbp
  486ceb:	c2 08 00             	ret    $0x8
  486cee:	cc                   	int3
  486cef:	cc                   	int3
  486cf0:	55                   	push   %rbp
  486cf1:	8b ec                	mov    %esp,%ebp
  486cf3:	83 ec 30             	sub    $0x30,%esp
  486cf6:	89 4d d0             	mov    %ecx,-0x30(%rbp)
  486cf9:	c6 45 ff 00          	movb   $0x0,-0x1(%rbp)
  486cfd:	c7 45 d8 00 00 00 00 	movl   $0x0,-0x28(%rbp)
  486d04:	8b 45 0c             	mov    0xc(%rbp),%eax
  486d07:	50                   	push   %rax
  486d08:	6a 00                	push   $0x0
  486d0a:	8b 4d d0             	mov    -0x30(%rbp),%ecx
  486d0d:	8b 49 74             	mov    0x74(%rcx),%ecx
  486d10:	e8 cb db f8 ff       	call   0x4148e0
  486d15:	8b 55 d0             	mov    -0x30(%rbp),%edx
  486d18:	8b 82 e8 00 00 00    	mov    0xe8(%rdx),%eax
  486d1e:	c1 e8 1c             	shr    $0x1c,%eax
  486d21:	83 e0 0f             	and    $0xf,%eax
  486d24:	89 45 ec             	mov    %eax,-0x14(%rbp)
  486d27:	8b 4d d0             	mov    -0x30(%rbp),%ecx
  486d2a:	8b 91 e8 00 00 00    	mov    0xe8(%rcx),%edx
  486d30:	c1 ea 18             	shr    $0x18,%edx
  486d33:	83 e2 0f             	and    $0xf,%edx
  486d36:	89 55 dc             	mov    %edx,-0x24(%rbp)
  486d39:	68 1c 30 66 00       	push   $0x66301c
  486d3e:	8b 4d d0             	mov    -0x30(%rbp),%ecx
  486d41:	81 c1 80 00 00 00    	add    $0x80,%ecx
  486d47:	e8 64 d0 f8 ff       	call   0x413db0
  486d4c:	85 c0                	test   %eax,%eax
  486d4e:	0f 85 d5 04 00 00    	jne    0x487229
  486d54:	8b 45 d0             	mov    -0x30(%rbp),%eax
  486d57:	83 b8 ec 00 00 00 00 	cmpl   $0x0,0xec(%rax)
  486d5e:	0f 85 c5 04 00 00    	jne    0x487229
  486d64:	c7 45 f4 00 00 15 00 	movl   $0x150000,-0xc(%rbp)
  486d6b:	eb 09                	jmp    0x486d76
  486d6d:	8b 4d f4             	mov    -0xc(%rbp),%ecx
  486d70:	83 c1 01             	add    $0x1,%ecx
  486d73:	89 4d f4             	mov    %ecx,-0xc(%rbp)
  486d76:	81 7d f4 00 00 19 00 	cmpl   $0x190000,-0xc(%rbp)
  486d7d:	0f 83 a6 04 00 00    	jae    0x487229
  486d83:	8b 55 d0             	mov    -0x30(%rbp),%edx
  486d86:	8b 82 14 02 00 00    	mov    0x214(%rdx),%eax
  486d8c:	8b 4d d0             	mov    -0x30(%rbp),%ecx
  486d8f:	8b 91 e4 00 00 00    	mov    0xe4(%rcx),%edx
  486d95:	0f b6 04 10          	movzbl (%rax,%rdx,1),%eax
  486d99:	8b 4d d0             	mov    -0x30(%rbp),%ecx
  486d9c:	8b 91 14 02 00 00    	mov    0x214(%rcx),%edx
  486da2:	8b 4d f4             	mov    -0xc(%rbp),%ecx
  486da5:	0f b6 14 0a          	movzbl (%rdx,%rcx,1),%edx
  486da9:	3b c2                	cmp    %edx,%eax
  486dab:	0f 85 73 04 00 00    	jne    0x487224
  486db1:	8b 45 d0             	mov    -0x30(%rbp),%eax
  486db4:	8b 88 e4 00 00 00    	mov    0xe4(%rax),%ecx
  486dba:	8b 55 d0             	mov    -0x30(%rbp),%edx
  486dbd:	8b 82 14 02 00 00    	mov    0x214(%rdx),%eax
  486dc3:	0f b6 4c 08 01       	movzbl 0x1(%rax,%rcx,1),%ecx
  486dc8:	8b 55 d0             	mov    -0x30(%rbp),%edx
  486dcb:	8b 82 14 02 00 00    	mov    0x214(%rdx),%eax
  486dd1:	8b 55 f4             	mov    -0xc(%rbp),%edx
  486dd4:	0f b6 44 10 01       	movzbl 0x1(%rax,%rdx,1),%eax
  486dd9:	3b c8                	cmp    %eax,%ecx
  486ddb:	0f 85 43 04 00 00    	jne    0x487224
  486de1:	8b 4d d0             	mov    -0x30(%rbp),%ecx
  486de4:	8b 91 e4 00 00 00    	mov    0xe4(%rcx),%edx
  486dea:	8b 45 d0             	mov    -0x30(%rbp),%eax
  486ded:	8b 88 14 02 00 00    	mov    0x214(%rax),%ecx
  486df3:	0f b6 54 11 02       	movzbl 0x2(%rcx,%rdx,1),%edx
  486df8:	8b 45 d0             	mov    -0x30(%rbp),%eax
  486dfb:	8b 88 14 02 00 00    	mov    0x214(%rax),%ecx
  486e01:	8b 45 f4             	mov    -0xc(%rbp),%eax
  486e04:	0f b6 4c 01 02       	movzbl 0x2(%rcx,%rax,1),%ecx
  486e09:	3b d1                	cmp    %ecx,%edx
  486e0b:	0f 85 13 04 00 00    	jne    0x487224
  486e11:	8b 55 d0             	mov    -0x30(%rbp),%edx
  486e14:	8b 82 e4 00 00 00    	mov    0xe4(%rdx),%eax
  486e1a:	8b 4d d0             	mov    -0x30(%rbp),%ecx
  486e1d:	8b 91 14 02 00 00    	mov    0x214(%rcx),%edx
  486e23:	0f b6 44 02 03       	movzbl 0x3(%rdx,%rax,1),%eax
  486e28:	8b 4d d0             	mov    -0x30(%rbp),%ecx
  486e2b:	8b 91 14 02 00 00    	mov    0x214(%rcx),%edx
  486e31:	8b 4d f4             	mov    -0xc(%rbp),%ecx
  486e34:	0f b6 54 0a 03       	movzbl 0x3(%rdx,%rcx,1),%edx
  486e39:	3b c2                	cmp    %edx,%eax
  486e3b:	0f 85 e3 03 00 00    	jne    0x487224
  486e41:	8b 45 d0             	mov    -0x30(%rbp),%eax
  486e44:	8b 88 e4 00 00 00    	mov    0xe4(%rax),%ecx
  486e4a:	8b 55 d0             	mov    -0x30(%rbp),%edx
  486e4d:	8b 82 14 02 00 00    	mov    0x214(%rdx),%eax
  486e53:	0f b6 4c 08 04       	movzbl 0x4(%rax,%rcx,1),%ecx
  486e58:	8b 55 d0             	mov    -0x30(%rbp),%edx
  486e5b:	8b 82 14 02 00 00    	mov    0x214(%rdx),%eax
  486e61:	8b 55 f4             	mov    -0xc(%rbp),%edx
  486e64:	0f b6 44 10 04       	movzbl 0x4(%rax,%rdx,1),%eax
  486e69:	3b c8                	cmp    %eax,%ecx
  486e6b:	0f 85 b3 03 00 00    	jne    0x487224
  486e71:	8b 4d d0             	mov    -0x30(%rbp),%ecx
  486e74:	8b 91 e4 00 00 00    	mov    0xe4(%rcx),%edx
  486e7a:	8b 45 d0             	mov    -0x30(%rbp),%eax
  486e7d:	8b 88 14 02 00 00    	mov    0x214(%rax),%ecx
  486e83:	0f b6 54 11 05       	movzbl 0x5(%rcx,%rdx,1),%edx
  486e88:	8b 45 d0             	mov    -0x30(%rbp),%eax
  486e8b:	8b 88 14 02 00 00    	mov    0x214(%rax),%ecx
  486e91:	8b 45 f4             	mov    -0xc(%rbp),%eax
  486e94:	0f b6 4c 01 05       	movzbl 0x5(%rcx,%rax,1),%ecx
  486e99:	3b d1                	cmp    %ecx,%edx
  486e9b:	0f 85 83 03 00 00    	jne    0x487224
  486ea1:	8b 55 d0             	mov    -0x30(%rbp),%edx
  486ea4:	8b 82 e4 00 00 00    	mov    0xe4(%rdx),%eax
  486eaa:	8b 4d d0             	mov    -0x30(%rbp),%ecx
  486ead:	8b 91 14 02 00 00    	mov    0x214(%rcx),%edx
  486eb3:	0f b6 44 02 06       	movzbl 0x6(%rdx,%rax,1),%eax
  486eb8:	8b 4d d0             	mov    -0x30(%rbp),%ecx
  486ebb:	8b 91 14 02 00 00    	mov    0x214(%rcx),%edx
  486ec1:	8b 4d f4             	mov    -0xc(%rbp),%ecx
  486ec4:	0f b6 54 0a 06       	movzbl 0x6(%rdx,%rcx,1),%edx
  486ec9:	3b c2                	cmp    %edx,%eax
  486ecb:	0f 85 53 03 00 00    	jne    0x487224
  486ed1:	8b 45 d0             	mov    -0x30(%rbp),%eax
  486ed4:	8b 88 e4 00 00 00    	mov    0xe4(%rax),%ecx
  486eda:	8b 55 d0             	mov    -0x30(%rbp),%edx
  486edd:	8b 82 14 02 00 00    	mov    0x214(%rdx),%eax
  486ee3:	0f b6 4c 08 07       	movzbl 0x7(%rax,%rcx,1),%ecx
  486ee8:	8b 55 d0             	mov    -0x30(%rbp),%edx
  486eeb:	8b 82 14 02 00 00    	mov    0x214(%rdx),%eax
  486ef1:	8b 55 f4             	mov    -0xc(%rbp),%edx
  486ef4:	0f b6 44 10 07       	movzbl 0x7(%rax,%rdx,1),%eax
  486ef9:	3b c8                	cmp    %eax,%ecx
  486efb:	0f 85 23 03 00 00    	jne    0x487224
  486f01:	8b 4d d0             	mov    -0x30(%rbp),%ecx
  486f04:	8b 91 e4 00 00 00    	mov    0xe4(%rcx),%edx
  486f0a:	8b 45 d0             	mov    -0x30(%rbp),%eax
  486f0d:	8b 88 14 02 00 00    	mov    0x214(%rax),%ecx
  486f13:	0f b6 54 11 08       	movzbl 0x8(%rcx,%rdx,1),%edx
  486f18:	8b 45 d0             	mov    -0x30(%rbp),%eax
  486f1b:	8b 88 14 02 00 00    	mov    0x214(%rax),%ecx
  486f21:	8b 45 f4             	mov    -0xc(%rbp),%eax
  486f24:	0f b6 4c 01 08       	movzbl 0x8(%rcx,%rax,1),%ecx
  486f29:	3b d1                	cmp    %ecx,%edx
  486f2b:	0f 85 f3 02 00 00    	jne    0x487224
  486f31:	8b 55 d0             	mov    -0x30(%rbp),%edx
  486f34:	8b 82 e4 00 00 00    	mov    0xe4(%rdx),%eax
  486f3a:	8b 4d d0             	mov    -0x30(%rbp),%ecx
  486f3d:	8b 91 14 02 00 00    	mov    0x214(%rcx),%edx
  486f43:	0f b6 44 02 09       	movzbl 0x9(%rdx,%rax,1),%eax
  486f48:	8b 4d d0             	mov    -0x30(%rbp),%ecx
  486f4b:	8b 91 14 02 00 00    	mov    0x214(%rcx),%edx
  486f51:	8b 4d f4             	mov    -0xc(%rbp),%ecx
  486f54:	0f b6 54 0a 09       	movzbl 0x9(%rdx,%rcx,1),%edx
  486f59:	3b c2                	cmp    %edx,%eax
  486f5b:	0f 85 c3 02 00 00    	jne    0x487224
  486f61:	8b 45 d0             	mov    -0x30(%rbp),%eax
  486f64:	8b 88 e4 00 00 00    	mov    0xe4(%rax),%ecx
  486f6a:	8b 55 d0             	mov    -0x30(%rbp),%edx
  486f6d:	8b 82 14 02 00 00    	mov    0x214(%rdx),%eax
  486f73:	0f b6 4c 08 0a       	movzbl 0xa(%rax,%rcx,1),%ecx
  486f78:	8b 55 d0             	mov    -0x30(%rbp),%edx
  486f7b:	8b 82 14 02 00 00    	mov    0x214(%rdx),%eax
  486f81:	8b 55 f4             	mov    -0xc(%rbp),%edx
  486f84:	0f b6 44 10 0a       	movzbl 0xa(%rax,%rdx,1),%eax
  486f89:	3b c8                	cmp    %eax,%ecx
  486f8b:	0f 85 93 02 00 00    	jne    0x487224
  486f91:	8b 4d d0             	mov    -0x30(%rbp),%ecx
  486f94:	8b 91 e4 00 00 00    	mov    0xe4(%rcx),%edx
  486f9a:	8b 45 d0             	mov    -0x30(%rbp),%eax
  486f9d:	8b 88 14 02 00 00    	mov    0x214(%rax),%ecx
  486fa3:	0f b6 54 11 0b       	movzbl 0xb(%rcx,%rdx,1),%edx
  486fa8:	8b 45 d0             	mov    -0x30(%rbp),%eax
  486fab:	8b 88 14 02 00 00    	mov    0x214(%rax),%ecx
  486fb1:	8b 45 f4             	mov    -0xc(%rbp),%eax
  486fb4:	0f b6 4c 01 0b       	movzbl 0xb(%rcx,%rax,1),%ecx
  486fb9:	3b d1                	cmp    %ecx,%edx
  486fbb:	0f 85 63 02 00 00    	jne    0x487224
  486fc1:	8b 55 d0             	mov    -0x30(%rbp),%edx
  486fc4:	8b 82 e4 00 00 00    	mov    0xe4(%rdx),%eax
  486fca:	8b 4d d0             	mov    -0x30(%rbp),%ecx
  486fcd:	8b 91 14 02 00 00    	mov    0x214(%rcx),%edx
  486fd3:	0f b6 44 02 0c       	movzbl 0xc(%rdx,%rax,1),%eax
  486fd8:	8b 4d d0             	mov    -0x30(%rbp),%ecx
  486fdb:	8b 91 14 02 00 00    	mov    0x214(%rcx),%edx
  486fe1:	8b 4d f4             	mov    -0xc(%rbp),%ecx
  486fe4:	0f b6 54 0a 0c       	movzbl 0xc(%rdx,%rcx,1),%edx
  486fe9:	3b c2                	cmp    %edx,%eax
  486feb:	0f 85 33 02 00 00    	jne    0x487224
  486ff1:	8b 45 d0             	mov    -0x30(%rbp),%eax
  486ff4:	8b 88 e4 00 00 00    	mov    0xe4(%rax),%ecx
  486ffa:	8b 55 d0             	mov    -0x30(%rbp),%edx
  486ffd:	8b 82 14 02 00 00    	mov    0x214(%rdx),%eax
  487003:	0f b6 4c 08 0d       	movzbl 0xd(%rax,%rcx,1),%ecx
  487008:	8b 55 d0             	mov    -0x30(%rbp),%edx
  48700b:	8b 82 14 02 00 00    	mov    0x214(%rdx),%eax
  487011:	8b 55 f4             	mov    -0xc(%rbp),%edx
  487014:	0f b6 44 10 0d       	movzbl 0xd(%rax,%rdx,1),%eax
  487019:	3b c8                	cmp    %eax,%ecx
  48701b:	0f 85 03 02 00 00    	jne    0x487224
  487021:	8b 4d d0             	mov    -0x30(%rbp),%ecx
  487024:	8b                   	.byte 0x8b
  487025:	91                   	xchg   %eax,%ecx
