---
title: Tóm tắt
source: content/E1-electricity-and-magnetism/10-faraday-law/summary.md
source_hash: "d0397673"
translator: agent:m1ch07
reviewed_by: ""
---

- Một từ thông biến thiên qua một mạch tạo ra một suất điện động trong mạch. Faraday tìm ra điều này năm 1831: một dòng điện chạy trong một cuộn dây khi dòng điện trong một cuộn dây thứ hai bắt đầu hoặc ngừng, hoặc khi một nam châm chuyển động ở gần nó. Một từ trường không đổi, dù mạnh tới đâu, cũng không tạo ra suất điện động trong một mạch đứng yên.
- Từ thông qua một mặt là $\Phi_B = \int \mathbf{B}\cdot\hat{\mathbf{n}}\,\mathrm{d}A$, hay $BA\cos\theta$ với một vòng phẳng trong một từ trường đều. Đơn vị của nó là vêbe, $\qty{1}{Wb} = \qty{1}{T m^2}$.
- Định luật Faraday: $\mathcal{E} = -\mathrm{d}\Phi_B/\mathrm{d}t$, và $-N\,\mathrm{d}\Phi_B/\mathrm{d}t$ với một cuộn dây $N$ vòng. Từ thông có thể biến thiên vì từ trường biến thiên, vì diện tích biến thiên, hoặc vì vòng quay. Một vôn là một vêbe trên giây.
- Định luật Lenz cho biết chiều: dòng điện cảm ứng tạo ra một từ trường chống lại sự biến thiên của từ thông, chứ không chống lại từ thông. Nó là dấu trừ của định luật Faraday, và nó suy ra từ sự bảo toàn năng lượng. Với dấu kia, một thanh trên hai thanh ray sẽ tự tăng tốc mà không có nguồn năng lượng nào.
- Một thanh chiều dài $\ell$ chuyển động với tốc độ $v$ cắt ngang một từ trường $B$ có suất điện động chuyển động $vB\ell$, do lực $q\mathbf{v}\times\mathbf{B}$ tác dụng lên các điện tích của nó. Dòng điện trong thanh chịu lực $B^2\ell^2v/R$ ngược với chuyển động. Công của lực đẩy trở thành nhiệt trong điện trở, $Fv = \mathcal{E}^2/R$. Một thanh được để trôi tự do chậm dần theo $v_0e^{-t/\tau}$, với $\tau = mR/(B^2\ell^2)$.
- Một cuộn dây $N$ vòng diện tích $A$ quay với tốc độ góc $\omega$ trong một từ trường $B$ là một máy phát điện: $\mathcal{E} = NBA\omega\sin\omega t$. Một cuộn dây 200 vòng diện tích $\qty{0.010}{m^2}$ trong từ trường $\qty{0.10}{T}$ ở tần số $\qty{50}{Hz}$ cho đỉnh $\qty{63}{V}$.
- Một từ trường biến thiên tạo ra một điện trường cảm ứng, kể cả trong chân không: $\oint_C \mathbf{E}\cdot\mathrm{d}\boldsymbol{\ell} = -\mathrm{d}/\mathrm{d}t \int_S \mathbf{B}\cdot\hat{\mathbf{n}}\,\mathrm{d}A$, hay $\nabla\times\mathbf{E} = -\partial\mathbf{B}/\partial t$. Các đường sức của nó khép kín, và công của nó quanh một vòng khác không, nên nó không có điện thế.
- Bên trong một ống dây dài có từ trường tăng, điện trường cảm ứng đi vòng quanh trục với độ lớn $(r/2)\,\mathrm{d}B/\mathrm{d}t$. Bên ngoài, nơi không có từ trường, nó giảm theo $1/r$. Betatron tăng tốc electron bằng một điện trường như vậy. Nó hoạt động khi từ thông qua quỹ đạo gấp đôi từ thông của một từ trường đều bằng từ trường tại quỹ đạo.
- Một từ thông biến thiên trong một miếng kim loại đẩy các dòng điện Foucault chạy theo những vòng kín trong kim loại. Theo định luật Lenz, chúng chống lại chuyển động sinh ra chúng, với một lực tăng theo tốc độ và theo độ dẫn điện. Chúng hãm tàu hỏa và nam châm trong ống, làm nóng nồi trên bếp từ, và gây lãng phí năng lượng trong lõi sắt của động cơ và máy biến áp, lõi này được ghép từ những lá mỏng để các dòng điện đó nhỏ.
- Một nam châm khối lượng $M$ và mômen $\mu$ rơi qua một ống có bán kính $a$, độ dày thành $w$ và độ dẫn điện $\sigma$ với tốc độ giới hạn $v_\text{t} = (1024/45)\,Mga^4/(\sigma w\mu_0^2\mu^2)$. Tốc độ này khoảng $\qty{0.1}{m/s}$ với một nam châm neodymi nhỏ trong một ống đồng.
- Một máy biến áp có hai cuộn dây trên một lõi sắt, lõi này dẫn cùng một từ thông biến thiên qua cả hai cuộn. Tỉ số các điện áp bằng tỉ số số vòng, $V_\text{s}/V_\text{p} = N_\text{s}/N_\text{p}$, và trong một máy biến áp lí tưởng, tỉ số các dòng điện bằng nghịch đảo tỉ số đó. Lưới điện tải điện ở hàng trăm kilôvôn, vì với cùng một công suất, hao phí trên đường dây tỉ lệ với $1/V^2$.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\Phi_B$ | từ thông | @sec:far-induction |
| $\mathcal{E}$ | suất điện động | @sec:far-induction |
| $N$ | số vòng của một cuộn dây | @sec:far-induction |
| $\tau$ | một hằng số thời gian | @sec:far-motional |
| $\mu$ | mômen từ của một nam châm | @sec:far-eddy |
| $\sigma$ | độ dẫn điện của một kim loại | @sec:far-eddy |
| $N_\text{p}$ | số vòng của cuộn sơ cấp của một máy biến áp | @sec:far-transformer |
| $N_\text{s}$ | số vòng của cuộn thứ cấp của một máy biến áp | @sec:far-transformer |
