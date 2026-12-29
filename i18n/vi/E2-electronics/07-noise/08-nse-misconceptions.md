---
title: Quan niệm sai
source: content/E2-electronics/07-noise/08-nse-misconceptions.md
source_hash: "7841bf57"
translator: agent
reviewed_by: ""
---

Có bốn ý sai về nhiễu thường gặp. Mỗi ý dưới đây đi kèm bằng chứng chống lại nó.

::: misconception mis:nse-bad-circuit (Nhiễu là dấu hiệu của một mạch làm kém)
Có những nhiễu là lỗi: tiếng ù từ một vòng đất, hay can nhiễu từ một dây điện lưới (@sec:nse-flicker). Nhiễu Johnson và nhiễu bắn thì không. Một điện trở ở nhiệt độ $T$ tạo ra $4k_\mathrm{B}TR$ trong mỗi héc dù nó được làm tốt đến đâu, vì cùng chuyển động của các điện tích của nó tạo nên điện trở của nó (@sec:nse-johnson). Một dòng điện gồm từng êlectron riêng lẻ tạo ra $2eI$, vì điện tích đến theo từng hạt (@sec:nse-shot). Trong @lab:nse-johnson-kb, một điện trở kín trong một hộp thiếc đóng kín vẫn cho nhiễu mà công thức dự đoán, và chỉ nhỏ hơn khi được làm lạnh. Thiết kế tốt đưa một mạch xuống tới các giới hạn này. Không thiết kế nào xuống dưới được chúng.
:::

::: misconception mis:nse-larger-noisier (Một điện trở lớn hơn luôn tạo ra nhiều nhiễu hơn)
Nhiễu hiệu điện thế của một điện trở tăng theo $\sqrt{R}$, nhưng nhiễu dòng điện của nó, $\sqrt{4k_\mathrm{B}T/R}$, lại giảm (@sec:nse-johnson). Cái nào đáng kể tùy vào mạch. Một điốt quang cấp một dòng điện, nên một tải lớn hơn cho một tín hiệu tăng theo $R$ và một nhiễu Johnson chỉ tăng theo $\sqrt{R}$. Tỉ số tín hiệu trên nhiễu của nó tốt lên, như trong @exr:nse-shot-tia. Điện dung mắc song song với một điện trở cũng chặn trên nhiễu của nó. Tổng bình phương trung bình trên $C$ là $k_\mathrm{B}T/C$ dù $R$ bằng bao nhiêu (@eq:nse-ktc). Trên @fig:nse-lab-spectra, nhiễu của $\qty{1}{MΩ}$ đã giảm trên $\qty{9}{kHz}$, và một điện trở lớn hơn sẽ mất nhiều dải hơn.
:::

::: misconception mis:nse-shield (Một màn chắn loại bỏ nhiễu Johnson)
Một màn chắn kim loại ngăn can nhiễu điện từ bên ngoài, như trường của một dây điện lưới (@sec:nse-flicker). Nhiễu Johnson không đến từ bên ngoài. Nó do nhiệt của chính điện trở tạo ra, nên màn chắn không tác động được tới nó. Trong @lab:nse-johnson-kb, hộp thiếc ngăn can nhiễu, và các điện trở vẫn cho $4k_\mathrm{B}TR$ trong mỗi héc. Muốn giảm nhiễu Johnson, hãy giảm $T$ hoặc $R$, hoặc thu hẹp dải. Cốc nước đá đã giảm nó khoảng 7 %, như tỉ số của các nhiệt độ cho biết.
:::

::: misconception mis:nse-average-flicker (Lấy trung bình lâu hơn thì loại bỏ được mọi nhiễu)
Một bản ghi dài gấp mười lần thu hẹp dải của giá trị trung bình còn một phần mười, nên độ tản mát của giá trị trung bình của một nhiễu trắng giảm còn $1/\sqrt{10}$ giá trị cũ. Một nhiễu $1/f$ giữ cùng một phần trong mỗi đêcac tần số (@sec:nse-flicker). Bản ghi dài hơn cũng vươn xuống thêm một đêcac, và đêcac ấy mang tới lượng nhiễu bằng lượng mà phép lấy trung bình đã bớt đi. Độ trôi của giá trị trung bình không nhỏ lại. Cách chữa là dời phép đo lên trên tần số gãy. Cả hai bài thực hành của chương này dùng dải từ $\qty{400}{Hz}$ tới $\qty{1.6}{kHz}$, trên tần số gãy của OPA2134 gần $\qty{90}{Hz}$ (@fig:nse-amp-density).
:::
