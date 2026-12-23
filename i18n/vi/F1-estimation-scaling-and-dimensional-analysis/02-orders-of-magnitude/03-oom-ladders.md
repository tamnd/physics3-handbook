---
title: Các thang của độ dài, thời gian, khối lượng và năng lượng
source: content/F1-estimation-scaling-and-dimensional-analysis/02-orders-of-magnitude/03-oom-ladders.md
source_hash: "60177302"
translator: agent:f1
reviewed_by: ""
---

Một thang của một đại lượng là một trục logarit với các vật của tự nhiên trên đó, mỗi nấc ứng với một lũy thừa của mười. @fig:oom-opening là thang của độ dài. Mục này thêm các thang của thời gian, khối lượng và năng lượng. Mỗi giá trị trên các thang được làm tròn, và chỉ bậc độ lớn của nó là quan trọng.

## Độ dài

Trên thang độ dài, một proton là $10^{-15}$ m, một nguyên tử $10^{-10}$ m, một tế bào $10^{-5}$ m và một người $10^{0}$ m. Trái Đất có bề ngang $1.3 \times 10^{7}$ m, và Mặt Trời cách nó $1.5 \times 10^{11}$ m [@williams2026]. Đĩa của Dải Ngân Hà có bề ngang khoảng $10^{21}$ m, và vũ trụ quan sát được khoảng $10^{27}$ m.

Các con số này trả lời các câu hỏi của @fig:oom-predict. Một người lớn hơn một nguyên tử 10 bậc độ lớn và nhỏ hơn vũ trụ 27 bậc, nên xét theo thừa số, một người gần một nguyên tử hơn. Trái Đất lớn hơn một người 7 bậc độ lớn, và một người lớn hơn một nguyên tử 10 bậc. Vậy xét theo thừa số, bước từ một nguyên tử đến một người lớn hơn một nghìn lần bước từ một người đến Trái Đất.

## Thời gian

Thang thời gian ở @fig:oom-ladder-time trải qua 43 bậc độ lớn, gần bằng thang độ dài. Ở dưới cùng là thời gian sống của quark top, hạt nặng nhất mà ta biết: khoảng $5 \times 10^{-25}$ s [@navas2024]. Nó phân rã trước khi có thể kết hợp với bất kì quark nào khác. Ánh sáng đi qua một nguyên tử trong $3 \times 10^{-19}$ s, và một chu kì của ánh sáng xanh lục kéo dài $2 \times 10^{-15}$ s. Một trái tim đập một lần trong khoảng 1 s, Trái Đất quay một vòng trong $8.6 \times 10^{4}$ s, và nó đi một vòng quanh Mặt Trời trong $3.2 \times 10^{7}$ s. Một đời người vào khoảng $2.5 \times 10^{9}$ s. Vũ trụ có tuổi $13.787 \times 10^{9}$ năm [@planck2020], tức là $4.35 \times 10^{17}$ s.

::: figure fig:oom-ladder-time {fig=f1-02-ladder-time width=1 interactive=oom-ladder-time}
Thang thời gian trên một trục logarit từ $10^{-25}$ s đến $10^{18}$ s. Nó cho thấy thời gian sống của quark top, ánh sáng đi qua một nguyên tử và một chu kì của ánh sáng xanh lục. Nó cũng cho thấy một nhịp tim, một ngày, một năm, một đời người và tuổi của vũ trụ [@navas2024; @planck2020]. Mỗi giá trị được làm tròn đến bậc độ lớn của nó.
:::

::: example ex:oom-heartbeats (Tuổi của vũ trụ tính bằng nhịp tim)
Một trái tim sẽ đập bao nhiêu lần kể từ khi vũ trụ bắt đầu?

*Dữ liệu vào.* Tuổi của vũ trụ là $T = \qty{4.35e17}{s}$ [@planck2020]. Một trái tim lúc nghỉ đập khoảng 70 lần một phút, tức là một tốc độ $R = \qty{1.17}{1/s}$.

*Số nhịp.* Số nhịp tim là
$$ N = R T = 5.1 \times 10^{17} . $$
Bậc độ lớn của nó là $10^{18}$, vì 5,1 lớn hơn 3,16. *Kiểm tra.* Một đời người có khoảng $3 \times 10^{9}$ nhịp tim (@est:fer-heartbeats). Tuổi của vũ trụ bằng $1.7 \times 10^{8}$ đời người, và $1.7 \times 10^{8} \times 3.1 \times 10^{9} = 5.3 \times 10^{17}$, gần với số nhịp trên.
:::

## Khối lượng

Thang khối lượng ở @fig:oom-ladder-mass dài hơn: hơn 72 bậc độ lớn từ electron đến Dải Ngân Hà. Electron có khối lượng $m_\mathrm{e} = \const[4]{m_e}$, và proton nặng hơn nó 1836 lần. Một hạt cát là $2 \times 10^{-7}$ kg (@ex:oom-sand-atoms), và một người khoảng 70 kg. Trái Đất có khối lượng $5.97 \times 10^{24}$ kg và Mặt Trời $1.99 \times 10^{30}$ kg [@williams2026; @williams2024sun]. Dải Ngân Hà, cùng với vật chất tối của nó, có khối lượng khoảng $1.3 \times 10^{12}$ lần khối lượng Mặt Trời, tức là $2.6 \times 10^{42}$ kg [@blandhawthorn2016].

::: figure fig:oom-ladder-mass {fig=f1-02-ladder-mass width=1}
Thang khối lượng trên một trục logarit từ $10^{-31}$ kg đến $10^{43}$ kg: electron, proton, một hạt cát, một người, Trái Đất, Mặt Trời và Dải Ngân Hà [@williams2026; @williams2024sun; @blandhawthorn2016]. Khoảng cách từ proton đến hạt cát là số proton và neutron trong hạt cát.
:::

## Năng lượng

Năng lượng của một photon ánh sáng xanh lục, có bước sóng 550 nm, là $3.6 \times 10^{-19}$ J. Một calo thực phẩm, tức là kilôcalo, bằng 4184 J, và thức ăn của một người lớn trong một ngày vào khoảng $10^{7}$ J. Vụ thử Trinity giải phóng $1.04 \times 10^{14}$ J, một đương lượng nổ 24,8 kilôtấn TNT [@selby2021]. Mặt Trời phát ra $3.8 \times 10^{26}$ J mỗi giây [@williams2024sun], nhiều hơn một triệu triệu vụ thử Trinity. Một siêu tân tinh giải phóng khoảng $10^{44}$ J. @fig:oom-ladder-energy đặt chúng lên một thang gồm 62 bậc độ lớn.

::: figure fig:oom-ladder-energy {fig=f1-02-ladder-energy width=1}
Thang năng lượng trên một trục logarit từ $10^{-20}$ J đến $10^{45}$ J. Nó cho thấy một photon ánh sáng xanh lục, một calo thực phẩm, thức ăn của một ngày, vụ thử Trinity, Mặt Trời trong một giây và một siêu tân tinh [@selby2021; @williams2024sun]. Mỗi giá trị được làm tròn đến bậc độ lớn của nó.
:::

Các thang có ích không chỉ như một hình vẽ. Một ước lượng rơi vào một nấc ở xa các nấc lân cận là dấu hiệu của một lỗi. Một chiếc ô tô ra kết quả có khối lượng $10^{6}$ kg, tức là nấc của một đoàn tàu, có một lỗi ở đơn vị hoặc ở các lũy thừa của mười.

::: check chk:oom-ladders
1. Thời gian sống của quark top và tuổi của vũ trụ cách nhau bao nhiêu bậc độ lớn?
2. Ánh sáng đi từ Mặt Trời đến Trái Đất. Hãy tìm thời gian đó từ khoảng cách $1.5 \times 10^{11}$ m, và đặt nó lên thang thời gian.
3. Bao nhiêu hạt cát của @ex:oom-sand-atoms có khối lượng bằng một người?
:::
