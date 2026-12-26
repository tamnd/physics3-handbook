---
title: Tóm tắt
source: content/Q2-quantum-mechanics/01-the-wave-function/summary.md
source_hash: "e92d8d8f"
translator: agent
reviewed_by: ""
---

- Hai đường đến một chỗ. Các số đếm phía sau hai khe không cộng với nhau. Các biên độ mới cộng với nhau, và số đếm là bình phương môđun của tổng, $P_{12} = |\Psi_1 + \Psi_2|^2$ (@eq:wfn-both). So với tổng các số đếm, có thêm số hạng thứ ba, $2\sqrt{P_1P_2}\cos\delta$ (@eq:wfn-cross-term). Số hạng này có thể âm, và khi đó đường thứ hai lấy bớt hạt đi. Với hai khe giống nhau, $P_{12} = 4P_1\cos^2(\pi d\,\theta/\lambda)$ (@eq:wfn-two-slit).
- Các con số của năm 2013. Electron $\qty{600}{eV}$ có bước sóng $\qty{50.07}{pm}$. Phía sau hai khe cách nhau $\qty{272}{nm}$, các vân sáng cách nhau $\qty{0.184}{mrad}$, và chỗ tối đầu tiên ở $\qty{0.092}{mrad}$. Trung bình trên một khoảng vân, số hạng thứ ba bằng không: không electron nào mất đi, chỉ có một số rơi vào chỗ khác.
- Pha. Pha chung cho mọi đường không làm thay đổi số đếm nào. Pha tương đối $\varphi$ giữa hai đường làm các vân dịch đi một phần $\varphi/(2\pi)$ của khoảng vân (@eq:wfn-shifted, @fig:wfn-phase-shift).
- Từ sóng đến số đếm. Mỗi hạt luôn được tìm thấy nguyên vẹn, ở một chỗ. $|\Psi|^2$ là mật độ xác suất, có đơn vị $\unit{m^-1}$ trong một chiều, và diện tích dưới nó là xác suất (@eq:wfn-interval). Với $N$ hạt, bạn trông đợi $Np$ hạt trong một dải, với độ lệch chuẩn $\sqrt{Np(1 - p)}$ (@eq:wfn-scatter). Nếu chỉ nhìn một dải tối, cần khoảng 1000 electron để phân định giữa cộng số đếm và cộng biên độ (@eq:wfn-needed).
- Hạt phải ở đâu đó. Diện tích dưới toàn bộ mật độ bằng 1 (@eq:wfn-norm). Muốn chuẩn hoá một dạng sóng, hãy bình phương nó, lấy tích phân, rồi chia cho căn bậc hai của kết quả (@eq:wfn-constant). Hàm Gauss có bề rộng $s$ có hệ số $(2\pi s^2)^{-1/4}$ (@eq:wfn-gaussian).
- Sóng phẳng không chuẩn hoá được. Nó dùng tốt cho phần giữa của một đoàn sóng dài, cho các tỉ số, và cho một chùm hạt. Với chùm hạt, $|A|^2$ là số hạt trên mỗi mét, và $R = |A|^2v$ là số hạt đến trong mỗi giây (@eq:wfn-beam).
- Có đúng là bình phương không? Phép bình phương nối nhiều nhất hai đường, nên hình ảnh của ba khe suy ra được từ các cặp và các khe đơn (@eq:wfn-three-sum). Phép kiểm tra $\varepsilon = 0$ (@eq:wfn-epsilon) không cần lí thuyết nào về các khe. Với laser yếu và máy đếm photon, phép đo năm 2010 cho $\kappa = 0{,}0034 \pm 0{,}0038$. Sai số của dụng cụ đặt ra giới hạn $|\kappa| < 0{,}01$ (@fig:wfn-kappa).
- Hai câu hỏi cho mỗi kết quả. Kết quả cách giá trị trông đợi mấy độ lệch chuẩn? Độ lệch chuẩn ấy bỏ sót điều gì?

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\theta$ | góc của một chỗ trên màn, nhìn từ hai khe | @sec:wfn-two-slits |
| $P_1$, $P_2$ | số đếm khi chỉ khe 1 hoặc chỉ khe 2 mở | @sec:wfn-two-slits |
| $P_{12}$ | số đếm khi cả hai khe mở | @sec:wfn-two-slits |
| $\Psi_1$, $\Psi_2$ | sóng của khe 1 và sóng của khe 2 tại màn | @sec:wfn-two-slits |
| $\delta$ | pha tương đối của hai sóng | @sec:wfn-two-slits |
| $d$ | khoảng cách giữa hai tâm khe | @sec:wfn-two-slits |
| $a$ | bề rộng của một khe | @sec:wfn-two-slits |
| $\lambda$ | bước sóng của electron | @sec:wfn-two-slits |
| $\varphi$ | pha thêm vào của một đường | @sec:wfn-two-slits |
| $\Psi(x,t)$ | hàm sóng | @sec:wfn-density |
| $N$ | số electron | @sec:wfn-density |
| $p$ | xác suất để một electron rơi vào một dải | @sec:wfn-density |
| $n$ | số đếm trong một dải | @sec:wfn-density |
| $\Delta n$ | độ lệch chuẩn của số đếm | @sec:wfn-density |
| $p_0$, $p_1$ | phần electron rơi vào dải tối, khi cộng số đếm và khi cộng biên độ | @sec:wfn-density |
| $f(x)$ | dạng của hàm sóng trước khi chuẩn hoá | @sec:wfn-normalization |
| $N$ | hệ số chuẩn hoá của hàm sóng | @sec:wfn-normalization |
| $b$ | độ dài mà trên đó hàm mũ hai phía giảm | @sec:wfn-normalization |
| $s$ | độ lệch chuẩn của mật độ Gauss | @sec:wfn-normalization |
| $p$ | động lượng của hạt | @sec:wfn-normalization |
| $k$ | số sóng của sóng phẳng | @sec:wfn-normalization |
| $\omega$ | tần số góc của sóng phẳng | @sec:wfn-normalization |
| $A$ | biên độ của sóng phẳng | @sec:wfn-normalization |
| $R$ | số hạt đến trong mỗi giây | @sec:wfn-normalization |
| $\varepsilon$ | phần mà ba khe cho thêm ngoài các cặp và các khe đơn | @sec:wfn-three-slits |
| $s$ | số mũ trong quy tắc của số đếm, bằng 2 với quy tắc Born | @sec:wfn-three-slits |
| $\delta_2$ | tổng các giá trị tuyệt đối của ba số hạng cặp | @sec:wfn-three-slits |
| $\kappa$ | tỉ số giữa $\varepsilon$ và $\delta_2$ | @sec:wfn-three-slits |
