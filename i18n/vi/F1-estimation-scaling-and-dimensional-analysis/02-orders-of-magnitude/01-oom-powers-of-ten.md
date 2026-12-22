---
title: Lũy thừa của mười
source: content/F1-estimation-scaling-and-dimensional-analysis/02-orders-of-magnitude/01-oom-powers-of-ten.md
source_hash: "0e6f2d5b"
translator: agent:f1
reviewed_by: ""
---

Một số viết bằng [[scientific-notation]] là một hệ số từ 1 đến dưới 10 nhân với một lũy thừa của mười. Bán kính Trái Đất là $6.378 \times 10^{6}$ m, và khối lượng của một electron là $9.11 \times 10^{-31}$ kg. Lũy thừa của mười cho độ lớn, và hệ số cho các chữ số. Kí hiệu này cũng cho thấy bao nhiêu chữ số đã biết. $6.378 \times 10^{6}$ m khẳng định bốn chữ số, còn $6 \times 10^{6}$ m khẳng định một chữ số.

## Bậc độ lớn

**Bậc độ lớn** của một đại lượng dương là lũy thừa của mười gần nó nhất trên một thang logarit. Viết đại lượng dưới dạng $x = a \times 10^{n}$ với $1 \le a < 10$. Bậc độ lớn là $10^{n}$ khi $a < \sqrt{10} = 3.16$, và là $10^{n+1}$ khi $a \ge 3.16$. Vậy bậc độ lớn của $3 \times 10^{5}$ là $10^{5}$, còn của $4 \times 10^{5}$ là $10^{6}$.

Ranh giới là $\sqrt{10}$ chứ không phải 5, vì $\sqrt{10}$ là trung bình nhân của 1 và 10: điểm giữa của một thừa số mười trên thang logarit (@sec:fer-bounds). Một số có $a = 4$ cách $10^{n+1}$ một thừa số 2,5 và cách $10^{n}$ một thừa số 4, nên nó gần $10^{n+1}$ hơn. Theo logarit, bậc độ lớn là $10^{k}$, trong đó $k$ là số nguyên gần $\log_{10} x$ nhất. Một số sách chỉ lấy số mũ $n$. Quy tắc đó dễ hơn, nhưng nó xếp $9 \times 10^{5}$ chung với $10^{5}$, cách nhau một thừa số 9. Sách này dùng quy tắc $\sqrt{10}$.

Hai đại lượng khác nhau $m$ bậc độ lớn khi tỉ số của chúng vào khoảng $10^{m}$. Trái Đất lớn hơn một người khoảng bảy bậc độ lớn, và một người lớn hơn một nguyên tử khoảng mười bậc độ lớn.

## Tích và thương

Khi nhân các lũy thừa của mười, ta cộng các số mũ, và khi chia, ta trừ chúng: $10^{a} \times 10^{b} = 10^{a+b}$ và $10^{a}/10^{b} = 10^{a-b}$. Để nhân hai số viết bằng kí hiệu khoa học, hãy nhân các hệ số và cộng các số mũ. Nếu hệ số mới bằng 10 hoặc lớn hơn, hãy chuyển một thừa số mười sang lũy thừa. Ví dụ,
$$ (6 \times 10^{23}) \times (5 \times 10^{-3}) = 30 \times 10^{20} = 3 \times 10^{21} . $$
Phép khai căn bậc hai chia đôi số mũ: $\sqrt{10^{8}} = 10^{4}$. Với một số mũ lẻ, hãy tách ra một thừa số mười trước, như ở @sec:fer-bounds.

## Các tiền tố SI

Một tiền tố đứng trước một đơn vị nhân đơn vị đó với một lũy thừa của mười: 1 km là $10^{3}$ m, và 1 ns là $10^{-9}$ s. SI có 24 tiền tố, một tiền tố cho mỗi lũy thừa bậc ba của mười từ $10^{-30}$ đến $10^{30}$, và thêm bốn tiền tố gần 1 (@fig:oom-prefixes). Bốn tiền tố mới nhất là ronna và quetta ở phía trên, rontô và quectô ở phía dưới. Chúng được thêm vào năm 2022 [@cgpm2022]. Khối lượng của Trái Đất vào khoảng 6 ronnagam, và khối lượng của một electron vào khoảng 1 rontôgam. Các tiền tố của SI có trong Tài liệu SI [@bipm2019].

::: figure fig:oom-prefixes {fig=f1-02-prefixes width=1}
Các tiền tố SI trên một trục logarit, với tên và kí hiệu của mỗi tiền tố ở phía trên. (a) Từ $10^{-30}$ đến $10^{0}$, và (b) từ $10^{0}$ đến $10^{30}$: các tiền tố cách nhau ba lũy thừa của mười. (c) Từ mili đến kilô, các tiền tố cách nhau một lũy thừa của mười. Bốn tiền tố ở hai đầu được thêm vào năm 2022.
:::

Một tiền tố không tạo ra một đại lượng mới. Một độ dài 3 km và một độ dài 3000 m là cùng một độ dài, viết theo hai cách. Tiền tố là một lũy thừa của mười mà đơn vị mang theo, và bạn có thể chuyển nó vào con số bất cứ lúc nào. Trong một phép tính, trước hết hãy viết mỗi đại lượng theo các đơn vị cơ bản, và các lũy thừa của mười sẽ tự sắp xếp.

::: example ex:oom-sand-atoms (Các nguyên tử trong một hạt cát)
Một hạt cát có bao nhiêu nguyên tử?

*Hạt cát.* Một hạt cát thạch anh có bề ngang khoảng 0,5 mm. Coi nó là một quả cầu đường kính $d = \qty{5e-4}{m}$. Thể tích của nó là
$$ V = \frac{\pi}{6} d^{3} = \qty{6.5e-11}{m^3} . $$
Thạch anh có khối lượng riêng $\rho = \qty{2.65e3}{kg/m^3}$, nên khối lượng là $m = \rho V = \qty{1.7e-7}{kg}$.

*Các nguyên tử.* Thạch anh là $\mathrm{SiO_2}$, với khối lượng mol 0,060 kg/mol và ba nguyên tử trong mỗi đơn vị. Hạt cát chứa $1.7 \times 10^{-7}/0.060 = 2.9 \times 10^{-6}$ mol, nên nó có
$$ 3 \times 2.9 \times 10^{-6} \times 6.0 \times 10^{23} = 5 \times 10^{18} $$
nguyên tử. *Kiểm tra.* Bậc độ lớn là $10^{19}$, vì 5 lớn hơn 3,16. Một bãi biển dài 1 km có khoảng $10^{15}$ hạt cát (@est:fer-sand). Vậy một hạt cát có nhiều nguyên tử hơn số hạt cát của hàng nghìn bãi biển.
:::

::: check chk:oom-powers-of-ten
1. Tìm bậc độ lớn của $2.9 \times 10^{4}$, của $3.3 \times 10^{4}$ và của $0.007$.
2. Viết 450 nm, 13 GW và 2,5 ps theo các đơn vị cơ bản với lũy thừa của mười.
3. Tìm $(8 \times 10^{-5}) \times (5 \times 10^{9})$ và $\sqrt{9 \times 10^{-7}}$.
:::
