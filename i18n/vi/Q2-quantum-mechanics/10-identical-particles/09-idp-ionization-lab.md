---
title: "Thực hành: những cái lớp trong một bảng số"
source: content/Q2-quantum-mechanics/10-identical-particles/09-idp-ionization-lab.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Bảng tuần hoàn treo trên tường của mọi lớp học, và các hàng của nó trông như một chuyện sở thích. Không phải vậy. Giả sử có người đưa cho bạn chỉ một con số cho mỗi nguyên tố, và không nói lời nào về hoá học. Bạn có tìm ra các lớp không? Và bạn có thấy được bức tranh đơn giản giải thích những bậc nào, và nó sai ở đâu không?

::: lab lab:idp-ionization (Lớp và bậc) {kind=data data=nist-ionization}
*Mục tiêu.* Tìm chỗ kết thúc của các lớp và những bậc đi xuống bên trong một hàng. Đo xem electron cuối cùng thấy bao nhiêu phần của hạt nhân. Sau đó thử lại lời giải thích của bậc thứ hai trong bốn hàng.

*Các con số từ đâu ra.* NIST tập hợp năng lượng ion hoá của mọi nguyên tố từ nhiều phòng thí nghiệm [@kramida2026]. @tbl:idp-ionization có những nguyên tố mà ở đó một mức s hoặc p đang được lấp. Các cột là các hàng của bảng tuần hoàn. Dòng "trước p" cho nguyên tố cuối cùng trước khi mức p bắt đầu.

| Vị trí | Hàng 2 | Hàng 3 | Hàng 4 | Hàng 5 |
| --- | --- | --- | --- | --- |
| đầu tiên, $\mathrm{s}^1$ | Li 5.392 | Na 5.139 | K 4.341 | Rb 4.177 |
| thứ hai, $\mathrm{s}^2$ | Be 9.323 | Mg 7.646 | Ca 6.113 | Sr 5.695 |
| trước p | Be 9.323 | Mg 7.646 | Zn 9.394 | Cd 8.994 |
| $\mathrm{p}^1$ | B 8.298 | Al 5.986 | Ga 5.999 | In 5.786 |
| $\mathrm{p}^2$ | C 11.260 | Si 8.152 | Ge 7.899 | Sn 7.344 |
| $\mathrm{p}^3$ | N 14.534 | P 10.487 | As 9.789 | Sb 8.608 |
| $\mathrm{p}^4$ | O 13.618 | S 10.360 | Se 9.752 | Te 9.010 |
| $\mathrm{p}^5$ | F 17.423 | Cl 12.968 | Br 11.814 | I 10.451 |
| $\mathrm{p}^6$ | Ne 21.565 | Ar 15.760 | Kr 14.000 | Xe 12.130 |

: Năng lượng ion hoá tính bằng electronvôn. Xesi, nguyên tố đầu tiên của hàng 6, có 3,894. {#tbl:idp-ionization}

*Các bước làm.* Bạn cần một máy tính bỏ túi và một tờ giấy kẻ ô vuông.

1. *Chỗ kết thúc.* Chia năng lượng của mỗi khí hiếm cho năng lượng của nguyên tố kế tiếp. Với neon, đó là $21{,}565/5{,}139$. Ngoài các bậc ấy, bậc đi xuống nào trong bảng là lớn nhất, và thừa số của nó là bao nhiêu?
2. *Các kim loại kiềm.* Tính $Z_\mathrm{eff} = n\sqrt{E/\qty{13.606}{eV}}$ cho liti, natri, kali, rubiđi và xesi, với $n = 2$ đến 6. Sau đó chia $n$ cho $Z_\mathrm{eff}$.
3. *Bậc thứ nhất.* So sánh "trước p" với $\mathrm{p}^1$. Trong mỗi hàng, bậc đi xuống lớn bao nhiêu?
4. *Bậc thứ hai.* So sánh $\mathrm{p}^3$ với $\mathrm{p}^4$ trong mỗi hàng. Năng lượng giảm ở những hàng nào?
5. *Một câu hỏi hay hơn.* Đáng lẽ năng lượng phải tăng theo từng proton. Vậy hãy hỏi $\mathrm{p}^4$ nằm thấp hơn chỗ mà nó đáng lẽ phải có là bao nhiêu. Vẽ $\mathrm{p}^1$, $\mathrm{p}^2$ và $\mathrm{p}^3$ của một hàng theo số electron p. Kẻ một đường thẳng từ điểm thứ nhất đến điểm thứ ba, rồi kéo dài nó đến vị trí thứ tư. Đọc khoảng hở giữa đường thẳng và $\mathrm{p}^4$.
6. Làm như vậy với cả bốn hàng. Khoảng hở thay đổi thế nào từ hàng này sang hàng khác? Hãy nêu một lí do.
7. Nửa sau của mức p cũng có ba điểm. Chúng có nằm trên một đường thẳng không?
:::

Hãy thử làm trước khi đọc tiếp. Việc này mất khoảng một giờ, phần lớn là để đọc số và vẽ.

## Bạn sẽ thấy gì

*Chỗ kết thúc.* Các thừa số là 4,2 cho neon, 3,6 cho agon, 3,4 cho kripton và 3,1 cho xenon. Bậc đi xuống lớn tiếp theo là bậc thứ nhất trong hàng, từ kẽm sang gali và từ cađimi sang inđi, với thừa số 1,6. Vậy chỗ kết thúc của các lớp hiện ra rõ ràng mà không cần đến hoá học.

*Các kim loại kiềm.* Điện tích nhìn thấy tăng chậm trong khi $Z$ tăng từ 3 lên 55:

| | Li | Na | K | Rb | Cs |
| --- | --- | --- | --- | --- | --- |
| $Z$ | 3 | 11 | 19 | 37 | 55 |
| $n$ | 2 | 3 | 4 | 5 | 6 |
| $Z_\mathrm{eff}$ | 1.26 | 1.84 | 2.26 | 2.77 | 3.21 |
| $n/Z_\mathrm{eff}$ | 1.59 | 1.63 | 1.77 | 1.80 | 1.87 |

: Electron cuối cùng của các kim loại kiềm. {#tbl:idp-alkali}

Dòng cuối là dòng đáng xem nhất. Nó hầu như không đổi. Số $n$ đếm xem ta đã dựng bao nhiêu lớp, nhưng electron cuối cùng chẳng bận tâm đến cách đếm của ta. Trong cả năm nguyên tử, nó sống như một electron của hiđrô với $n$ nhỏ hơn 2 một chút.

*Bậc thứ nhất.* Năng lượng giảm 1,0, 1,7, 3,4 và $\qty{3.2}{eV}$. Nó giảm trong mọi hàng, đúng như sự chắn nói. Ở hàng 4 và hàng 5, bậc lớn hơn, vì có mười nguyên tố d nằm ở giữa. Mười proton đã được thêm vào ở đó. Mười electron d che chúng rất kém đối với một electron s, và che tốt đối với một electron p.

*Bậc thứ hai.* Từ $\mathrm{p}^3$ sang $\mathrm{p}^4$, năng lượng giảm 0,92, 0,13 và $\qty{0.04}{eV}$ trong các hàng 2, 3 và 4. Trong hàng 5, nó *tăng* $\qty{0.40}{eV}$. Nếu dừng ở đây, bạn sẽ nói rằng lời giải thích không đúng với telu.

*Câu hỏi hay hơn.* Bây giờ hãy lấy khoảng hở dưới đường thẳng, @fig:idp-lab-gaps. Trong hàng 2, đường thẳng dẫn đến $\qty{17.65}{eV}$, còn oxi có 13,62. Khoảng hở là $\qty{4.0}{eV}$. Trong các hàng khác, nó là 2,4, 1,9 và $\qty{1.0}{eV}$. Vậy bậc này có trong cả bốn hàng. Ở hàng 5, đường đi lên đủ dốc để giấu nó đi.

::: figure fig:idp-lab-gaps {fig=q2-10-lab-gaps width=1}
Năng lượng ion hoá trong bốn hàng khi một mức p đang được lấp. Các đường đứt nét đi qua điểm thứ nhất và điểm thứ ba. Các đoạn đỏ là khoảng hở ở nguyên tố thứ tư.
:::

Vì sao khoảng hở nhỏ dần? Nó là phần lực đẩy thêm giữa hai electron dùng chung một hàm. Trong một đám mây lớn, hai electron ở xa nhau hơn tính theo trung bình, nên lực đẩy nhỏ hơn. Các đám mây p lớn dần từ hàng này sang hàng khác, và khoảng hở co lại. Nửa sau của mức p lại gần như là một đường thẳng, bị dời xuống đúng bằng khoảng hở.

## Chỗ bức tranh dừng lại

Hãy đi thêm một hàng, và một điều mới xuất hiện. Trong hàng 6, tali, chì và bitmut có 6,108, 7,417 và $\qty{7.286}{eV}$. Năng lượng đã giảm ngay ở electron p thứ *ba*, và không có gì trong chương này giải thích được. Trong những nguyên tử có hạt nhân mạnh như thế, các electron rất nhanh, và mỗi spin bị buộc vào chuyển động của electron mang nó. Khi ấy chính mức p tách thành hai mức, một mức có hai chỗ và một mức có bốn chỗ. Bitmut phải bắt đầu mức thứ hai. Chương 11 cho thấy sự tách này từ đâu mà ra.

::: check chk:idp-lab
1. Một người bạn tìm khoảng hở của hàng 2 theo cách khác. Bạn ấy chỉ kẻ đường thẳng qua nitơ và cacbon, và được $\qty{4.2}{eV}$. Đây có phải là một mâu thuẫn không?
2. Vì sao bạn không thể dùng năng lượng ion hoá của các nguyên tố d để tìm chỗ kết thúc của các lớp?
3. Bảng sẽ trông thế nào nếu electron không có spin? Trong hai bậc, bậc nào còn lại?
:::
