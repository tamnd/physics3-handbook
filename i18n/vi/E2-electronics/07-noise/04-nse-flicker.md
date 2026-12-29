---
title: Nhiễu $1/f$ và can nhiễu
source: content/E2-electronics/07-noise/04-nse-flicker.md
source_hash: "46f44017"
translator: agent
reviewed_by: ""
---

Nhiễu Johnson và nhiễu bắn là nhiễu trắng, và mỗi loại suy ra từ vật lí chỉ trong một dòng. Các phổ thật còn cho thấy hai điều nữa. Ở tần số thấp, nhiễu tăng lên, càng nhìn xuống thấp càng dốc. Và ở tần số của điện lưới, những vạch nhọn nhô lên khỏi nền. Không điều nào có một công thức cùng loại. Cả hai đều nhận ra được trong một phổ, và cả hai đều giữ được nhỏ.

## Nhiễu tăng dần về phía tần số thấp

::: figure fig:nse-flicker {fig=e2-07-flicker width=1}
Mật độ phổ của một bộ khuếch đại có nhiễu trắng $\qty{8}{nV/\sqrt{Hz}}$ và tần số gãy $1/f$ ở $\qty{100}{Hz}$, trên thang logarit. Dưới tần số gãy, căn của mật độ đi theo $1/\sqrt{f}$, một độ dốc $-1/2$ trên các thang này. Mỗi đêcac tần số dưới tần số gãy chứa cùng một bình phương trung bình của nhiễu $1/f$, $(\qty{121}{nV})^2$.
:::

Hãy đo nhiễu của một tranzito, một bộ khuếch đại thuật toán hay một điện trở than có dòng điện chạy qua, và phổ của nó đi lên ở phía trái, như trên @fig:nse-flicker. Mật độ đi theo $1/f$:
$$ S_V(f) = S_\mathrm{w}\left(1 + \frac{f_\mathrm{c}}{f}\right) , $$ {#eq:nse-flicker}
trong đó $S_\mathrm{w}$ là nền trắng và $f_\mathrm{c}$ là *tần số gãy*, tần số mà ở đó hai phần bằng nhau.

::: definition def:nse-flicker (Nhiễu nhấp nháy)
Một **nhiễu nhấp nháy**, hay **nhiễu $1/f$**, có mật độ phổ giảm tỉ lệ với $1/f$. **Tần số gãy** của một linh kiện là tần số mà ở đó nhiễu $1/f$ của nó bằng nhiễu trắng của nó.
:::

Cùng một quy luật xuất hiện ở những nơi chẳng liên quan gì tới nhau: điện trở của màng than, dòng điện của tranzito, cao độ của âm nhạc, nhịp của một đồng hồ thạch anh. Không có một nguyên nhân chung nào giải thích tất cả. Với một linh kiện, bảng dữ liệu cho tần số gãy, và người thiết kế mạch làm việc với con số ấy.

Nhiễu $1/f$ có một tính chất lạ. Bình phương trung bình trong một dải từ $f_1$ tới $f_2$ là
$$ \int_{f_1}^{f_2} S_\mathrm{w}\frac{f_\mathrm{c}}{f}\,\mathrm{d}f = S_\mathrm{w} f_\mathrm{c}\ln\frac{f_2}{f_1} . $$
Nó chỉ phụ thuộc vào tỉ số của hai biên. Vậy mỗi đêcac chứa cùng một phần: từ $\qty{1}{Hz}$ tới $\qty{10}{Hz}$ bằng từ $\qty{0.1}{Hz}$ tới $\qty{1}{Hz}$. Với bộ khuếch đại của @fig:nse-flicker, phần ấy là $(\qty{121}{nV})^2$ cho mỗi đêcac.

## Khi nào nhiễu $1/f$ đáng kể

Trong dải nghe được, nó hầu như không đáng kể. Với bộ khuếch đại của @fig:nse-flicker, từ $\qty{20}{Hz}$ tới $\qty{20}{kHz}$, phần trắng cho $\qty{1.13}{\mu V}$, còn phần $1/f$ thêm ba đêcac, mỗi đêcac $\qty{121}{nV}$. Cộng theo căn bậc hai của tổng bình phương, tổng là $\qty{1.15}{\mu V}$, chỉ hơn 2 %.

Với các tín hiệu chậm, nó chiếm ưu thế. Một nhiệt kế, một cảm biến biến dạng hay một cái cân được đọc dưới $\qty{10}{Hz}$. Từ $\qty{0.1}{Hz}$ tới $\qty{10}{Hz}$, phần trắng của cùng bộ khuếch đại ấy cho $\qty{25}{nV}$, nhưng phần $1/f$ cho $\qty{172}{nV}$. Vì thế các bảng dữ liệu ghi nhiễu của dải này.

Chờ lâu hơn có giúp gì không? Câu hỏi này giấu hai câu hỏi. Câu thứ nhất là giá trị trung bình tản mát bao nhiêu từ bản ghi này sang bản ghi khác. Với nhiễu trắng, độ tản mát giảm khi bạn lấy trung bình trên thời gian dài hơn, vì dải hẹp lại. Với nhiễu $1/f$ thì không. Giá trị trung bình trên thời gian $T$ cắt đi những gì nằm trên khoảng $1/T$. Phép so sánh một giá trị trung bình với giá trị kế tiếp cắt đi những gì nằm thấp hơn nhiều. Dải ấy có tỉ số hai biên cố định, nên nó chứa cùng một phần nhiễu $1/f$ với mọi $T$. Câu thứ hai là các giá trị trong một bản ghi trải rộng bao nhiêu. Một bản ghi dài hơn vươn xuống những tần số thấp hơn, và mỗi đêcac mới mang tới trọn phần của nó. Dài gấp mười lần thì thêm một đêcac, nên bản ghi trải rộng hơn. Đó là lí do số đọc của một hiệu điện thế không đổi cứ trôi, dù bạn lấy trung bình lâu bao nhiêu.

Cách chữa là dời tín hiệu đi. Hãy bật tắt nó, hoặc cho nó điều khiển một hàm sin, ở một tần số cao hơn hẳn tần số gãy, và đo nó ở đó. Nhiễu ở tần số ấy là nhiễu trắng. Đó là ý tưởng của bộ khuếch đại khóa pha ở Chương 11.

## Tiếng ù

::: figure fig:nse-hum {fig=e2-07-hum width=1}
Một phổ của nhiễu ở đầu vào của một card âm thanh, mô phỏng, với các vạch tiếng ù ở $\qty{50}{Hz}$ và các bội số của nó trên một nền trắng $\qty{20}{nV/\sqrt{Hz}}$. Nó được vẽ dưới dạng mật độ với các khoảng tần số rộng $\qty{10}{Hz}$ và $\qty{2.5}{Hz}$. Nền vẫn ở nguyên chỗ. Một vạch nằm trọn trong một khoảng tần số, nên căn của nó cao gấp đôi khi khoảng tần số hẹp còn một phần tư. Các hài bậc lẻ ở 150 và 250 Hz sinh ra từ các xung dòng điện mà mạch chỉnh lưu kéo.
:::

Điều thứ hai trong một phổ thật là một tập các vạch hẹp ở $\qty{50}{Hz}$ và các bội số của nó, như trên @fig:nse-hum. Đó là *tiếng ù*, bắt được từ dây điện lưới quanh mạch. Theo nghĩa chặt, nó không phải nhiễu: nó là một tín hiệu từ bên ngoài, ở những tần số bạn biết trước. Hai vạch tiếng ù từ cùng một nguồn không độc lập, và chúng không cộng theo căn bậc hai của tổng bình phương.

Làm sao phân biệt một vạch với nhiễu trong một phổ? Hãy đổi độ rộng của các khoảng tần số. Nhiễu trải ra trên mọi khoảng tần số, nên một khoảng rộng bằng một nửa chứa một nửa bình phương trung bình của nó. Một hàm sin $\qty{50}{Hz}$ nằm trong một khoảng tần số với trọn công suất của nó, dù độ rộng thế nào. Bạn thấy gì thì tùy loại phổ. Trong một phổ của giá trị hiệu dụng trong mỗi khoảng tần số, nền hạ xuống $\sqrt{2}$ lần còn các vạch ở nguyên chỗ. Một mật độ chia bình phương trung bình của mỗi khoảng tần số cho độ rộng của nó, như trên @fig:nse-hum. Ở đó nền đứng yên, và mỗi vạch nhô cao lên $\sqrt{2}$ lần. Đằng nào thì các vạch và nền cũng tách xa nhau, và điều đó cho bạn biết ngay cái nào là cái nào.

Tiếng ù lọt vào theo ba đường.

*Ghép từ.* Dòng điện trong một dây điện lưới tạo ra một từ trường đổi chiều 50 lần mỗi giây. Một vòng dây diện tích $A$ nằm trong từ trường ấy nhận một suất điện động có giá trị đỉnh $2\pi f B A$, theo định luật Faraday. Một vòng $\qty{10}{cm^2}$ trong từ trường $\qty{1}{\mu T}$ nhận $\qty{0.31}{\mu V}$ giá trị đỉnh, tức $\qty{0.22}{\mu V}$ hiệu dụng. Con số ấy lớn khoảng 17 lần nhiễu của $\qty{10}{kΩ}$ trong một khoảng tần số $\qty{1}{Hz}$, $\qty{12.7}{nV}$ hiệu dụng. Cách chữa là một vòng nhỏ: giữ các dây của một tín hiệu sát nhau, hoặc xoắn chúng lại.

*Ghép điện.* Một dây nằm gần một dây điện lưới tạo với nó một tụ điện nhỏ. Một điện dung $\qty{1}{pF}$ nối với $\qty{230}{V}$ ở $\qty{50}{Hz}$ cho qua một dòng điện $\qty{72}{nA}$. Vào một đầu vào $\qty{1}{MΩ}$, đó là $\qty{72}{mV}$, gấp hàng nghìn lần nhiễu Johnson của nó. Vào $\qty{10}{kΩ}$, nó nhỏ hơn một trăm lần. Cách chữa là một màn chắn, một tấm kim loại nối đất, hoặc một trở kháng thấp.

*Vòng đất.* Hai thiết bị cùng nối với dây đất của điện lưới, và cũng nối với nhau bằng một sợi cáp, khép thành một vòng. Dòng điện chạy quanh vòng, và độ sụt áp của nó dọc dây đất của cáp cộng vào tín hiệu. Cách chữa là một đường duy nhất xuống đất, hoặc một cục pin. Máy tính xách tay trong các bài thực hành của chương này chạy bằng pin vì lí do ấy.

Một màn chắn chặn được ghép điện, nhưng nó không làm gì được nhiễu Johnson của các điện trở bên trong. Nhiễu ấy do nhiệt của chính điện trở tạo ra, không phải bắt được từ bên ngoài.

::: check chk:nse-flicker
1. Một bộ khuếch đại thuật toán có nhiễu trắng $\qty{10}{nV/\sqrt{Hz}}$ và tần số gãy ở $\qty{10}{Hz}$. Tìm mật độ nhiễu ở $\qty{1}{Hz}$ và ở $\qty{1}{kHz}$.
2. Bạn lấy trung bình một hiệu điện thế không đổi trên các bản ghi dài $\qty{10}{s}$, rồi trên các bản ghi dài $\qty{100}{s}$. Nhiễu của nó hoàn toàn là nhiễu $1/f$. Độ tản mát của giá trị trung bình từ bản ghi này sang bản ghi khác nhỏ đi, lớn lên hay giữ nguyên?
3. Trong một phổ của giá trị hiệu dụng trong mỗi khoảng tần số, một vạch giữ nguyên độ cao khi bạn giảm độ rộng của các khoảng tần số đi một nửa. Nó là nhiễu hay tiếng ù?
:::
