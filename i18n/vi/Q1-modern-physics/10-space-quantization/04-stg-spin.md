---
title: Spin
source: content/Q1-modern-physics/10-space-quantization/04-stg-spin.md
source_hash: "aed498f6"
translator: agent
reviewed_by: ""
---

Mômen từ quỹ đạo cho $2l + 1$ chùm, và $2l + 1$ luôn là số lẻ. Vậy hai chùm của bạc hoàn toàn không thể đến từ một quỹ đạo. Bạc có 47 electron. Bốn mươi sáu electron lấp đầy các phân lớp kín, trong đó mỗi mômen từ quỹ đạo đi cặp với một mômen ngược chiều, nên các mômen triệt tiêu nhau. Electron cuối cùng ở trạng thái 5s, với $l = 0$. Mômen động lượng quỹ đạo của nó bằng không, và mômen từ quỹ đạo cũng vậy. Theo @law:stg-space-quantization, chùm bạc đáng lẽ không tách chút nào. Mục này tìm mômen từ đã làm nó tách.

## Spin của electron

Năm 1925, George Uhlenbeck và Samuel Goudsmit, hai sinh viên ở Leiden, đề xuất rằng electron tự quay quanh mình [@uhlenbeck1925; @uhlenbeck1926]. Họ muốn giải thích các vạch kép trong phổ kim loại kiềm và hiệu ứng Zeeman, chứ không phải thí nghiệm của Gerlach và Stern. Electron mang một mômen động lượng riêng, gọi là **spin** $\mathbf{S}$, với số lượng tử $s = \tfrac12$. Độ lớn của nó là $\sqrt{s(s+1)}\,\hbar = \sqrt{3/4}\,\hbar = 0{,}866\,\hbar$. Giống mômen động lượng quỹ đạo, spin bị lượng tử hoá không gian, nhưng thành phần của nó dọc theo một trục chỉ nhận $2s + 1 = 2$ giá trị
$$
S_z = m_s\hbar, \qquad m_s = \pm\tfrac12.
$$ {#eq:stg-sz}
Vectơ spin nằm trên một trong hai mặt nón, hợp với trục hoặc với chiều ngược của trục một góc $54{,}7^\circ$, @fig:stg-spin-cone. Không được hiểu theo nghĩa đen hình ảnh một quả cầu tự quay. Một quả cầu cỡ electron sẽ cần bề mặt chuyển động nhanh hơn ánh sáng mới mang được mômen động lượng này. Spin là một tính chất của electron, giống như điện tích của nó, và không có mô hình cổ điển nào.

::: figure fig:stg-spin-cone {fig=q1-10-spin-cone width=0.75}
Spin của electron trong mô hình vectơ. Độ lớn của nó là $\sqrt{3/4}\,\hbar$, và thành phần dọc theo $z$ là $+\tfrac12\hbar$ hoặc $-\tfrac12\hbar$, @eq:stg-sz. Vectơ nằm trên một trong hai mặt nón hợp với trục một góc $54{,}7^\circ$.
:::

## Mômen từ của spin

Với một quỹ đạo, mômen từ một magneton Bohr đi kèm mômen động lượng $\hbar$. Spin có thành phần $\tfrac12\hbar$, nên theo quy tắc của quỹ đạo, nó sẽ mang nửa magneton Bohr. Để giải thích các phổ, Uhlenbeck và Goudsmit phải gán cho nó gấp đôi như vậy, trọn một magneton Bohr. Ta viết mômen từ của một mômen động lượng bằng quy tắc quỹ đạo nhân với một số, gọi là **thừa số g**. Với spin,
$$
\boldsymbol{\mu}_s = -g\,\frac{e}{2m_\mathrm{e}}\,\mathbf{S}, \qquad \mu_z = -g\,m_s\,\mu_\mathrm{B}.
$$ {#eq:stg-spin-moment}
Quỹ đạo có $g = 1$, theo @eq:stg-orbital-moment. Spin của electron có $g = 2{,}00231930436$ [@mohr2025]. Lí thuyết năm 1928 của Dirac cho đúng bằng 2, còn phần dư nhỏ đến từ điện động lực học lượng tử. Hai cách đặt $m_s = \pm\tfrac12$ cho
$$
\mu_z = \mp 1.00116\,\mu_\mathrm{B}.
$$
Bạc có một electron không ghép cặp và không có mômen từ quỹ đạo. Vậy mômen từ của nó là mômen từ spin của electron ấy, với hai giá trị của $\mu_z$ chỉ khác nhau về dấu. Điều đó giải thích hai chùm, không có nguyên tử nào ở giữa, và mômen từ một magneton Bohr.

::: figure fig:stg-spots {fig=q1-10-spots width=1}
Các chùm dự kiến với mômen từ có $\mu_z = -m_l\mu_\mathrm{B}$, @eq:stg-muz-orbit, và với spin của bạc, @eq:stg-spin-moment. Mômen từ quỹ đạo luôn cho một số lẻ chùm. Spin cho hai chùm, ở $\pm 1{,}00\,\mu_\mathrm{B}$.
:::

## Một sự trùng hợp may mắn

Năm 1922, sự phù hợp trông có vẻ trọn vẹn: hai chùm như Bohr đã nói, và mômen từ một magneton Bohr. Cả hai nửa đều dựa trên một sai lầm tự bù trừ. Mômen từ không đến từ một quỹ đạo có $L = \hbar$. Nó đến từ một spin $\tfrac12\hbar$ với thừa số g bằng 2, và thừa số một nửa với thừa số 2 triệt tiêu nhau trong $g\,m_s = 1{,}00116$ [@toennies2011]. Không ai nhận ra điều này ngay. Năm 1927, Phipps và Taylor cho một chùm nguyên tử hiđrô ở trạng thái cơ bản đi qua một gradient [@phipps1927]. Hiđrô có một electron với $l = 0$, nên hoàn toàn không có mômen từ quỹ đạo. Chùm vẫn tách đôi, với mômen từ một magneton Bohr. Chỉ spin mới làm được điều đó. Dù vậy, phải đến năm 1937 mới có một cuốn sách lần đầu nêu spin là nguyên nhân làm chùm bạc tách đôi [@toennies2011].

Thí nghiệm cho thấy nhiều hơn những gì người làm ra nó khẳng định. Một thành phần của mômen từ nguyên tử nhận các giá trị rời rạc, như @law:stg-space-quantization phát biểu. Electron có một nam châm thuộc về chính nó chứ không thuộc về quỹ đạo. Và phép đo $\mu_z$ chỉ cho một trong hai đáp số, không bao giờ cho giá trị ở giữa, dù trong lò các mômen hướng thế nào. Q2 xây dựng cơ học lượng tử trên sự kiện cuối cùng này.

::: check chk:stg-spin
1. Một chùm nguyên tử có $l = 3$ và không có mômen từ spin đi qua một gradient. Có bao nhiêu chùm đi ra?
2. Vì sao chùm nguyên tử hiđrô ở trạng thái cơ bản lại tách đôi, dù mômen động lượng quỹ đạo của chúng bằng không?
3. Vết của bạc sẽ trông thế nào nếu spin của electron có $g = 1$?
:::
