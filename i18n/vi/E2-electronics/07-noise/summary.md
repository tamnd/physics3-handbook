---
title: Tóm tắt
source: content/E2-electronics/07-noise/summary.md
source_hash: "5a570647"
translator: agent
reviewed_by: ""
---

- Một nhiễu không có giá trị kế tiếp xác định, nhưng các giá trị trung bình của nó giữ nguyên. Độ lớn của nó là giá trị hiệu dụng, bằng độ lệch chuẩn $\sigma$ khi giá trị trung bình bằng không. Nhiễu của một điện trở tuân theo đường cong hình chuông, và một vết nhiễu trông cao khoảng $6\sigma$.
- Các nhiễu độc lập cộng theo căn bậc hai của tổng bình phương: các bình phương trung bình của chúng cộng lại. Nguồn lớn nhất quyết định tổng, nên hãy xử lí nó trước. Một nhiễu và một bản sao của nó, hay hai vạch tiếng ù từ cùng một nguồn, cộng như các hiệu điện thế thông thường.
- Mật độ phổ $S_V$ là bình phương trung bình trong mỗi héc của dải, tính bằng $\mathrm{V^2/Hz}$. Căn của nó, tính bằng $\mathrm{nV/Hz^{1/2}}$, là giá trị hiệu dụng trong một dải $\qty{1}{Hz}$. Một nhiễu trắng có cùng mật độ ở mọi tần số, và giá trị hiệu dụng của nó tăng theo $\sqrt{\Delta f}$.
- Băng thông nhiễu $B_\mathrm{n}$ của một bộ lọc là độ rộng của một dải lí tưởng cho qua cùng một nhiễu trắng. Với một bộ lọc thông thấp RC, nó bằng $(\pi/2)f_\mathrm{c} = 1/(4RC)$.
- Tỉ số tín hiệu trên nhiễu so sánh các bình phương trung bình của tín hiệu và của nhiễu trong cùng một dải. Một dải hẹp hơn quanh một hàm sin hạ nhiễu xuống và giữ nguyên tín hiệu.
- Phương pháp Welch tìm một phổ từ giá trị trung bình của các phổ của $M$ đoạn. Mỗi khoảng tần số của một đoạn tản mát cỡ chính độ lớn của nó, và giá trị trung bình của $M$ đoạn tản mát cỡ $1/\sqrt{M}$.
- Mọi điện trở đều tạo ra nhiễu Johnson $S_V = 4k_\mathrm{B}TR$, trắng và như nhau với mọi vật liệu: $\qty{12.7}{nV/Hz^{1/2}}$ cho $\qty{10}{kΩ}$ ở $\qty{20}{°C}$. Có thể vẽ nó thành một nguồn hiệu điện thế $4k_\mathrm{B}TR$ mắc nối tiếp hay một nguồn dòng $4k_\mathrm{B}T/R$ mắc song song. Số liệu năm 1928 của Johnson cho $k_\mathrm{B}$ thấp hơn giá trị chính xác 8 %.
- Nyquist suy ra nó từ định luật II của nhiệt động lực học và định lí phân bố đều năng lượng: một điện trở cho một tải nhiều nhất $k_\mathrm{B}T\,\Delta f$, tức $-174$ dBm trong mỗi héc. Một điện trở và một tụ điện cho $\overline{v^2} = k_\mathrm{B}T/C$ trên tụ điện, dù $R$ bằng bao nhiêu.
- Một dòng điện gồm các điện tích độc lập mang nhiễu bắn $S_I = 2eI$. Phần của nó trong dòng điện giảm theo $1/\sqrt{I}$. Nó vượt quá nhiễu Johnson của một điện trở $R$ mà nó chạy qua khi $IR > 2k_\mathrm{B}T/e = \qty{50.5}{mV}$. Độ lớn của nó đếm điện tích của các hạt tải điện.
- Nhiễu bắn thuộc về các lớp chuyển tiếp, đèn điện tử và điốt quang. Trong một kim loại, các electron đẩy nhau, và một điện trở có dòng điện chạy qua hầu như không có nhiễu bắn.
- Nhiều linh kiện thêm một nhiễu $1/f$, $S_V = S_\mathrm{w}(1 + f_\mathrm{c}/f)$, với tần số gãy $f_\mathrm{c}$. Mỗi đêcac chứa cùng một bình phương trung bình, nên lấy trung bình lâu hơn không làm giảm độ tản mát của giá trị trung bình, còn một bản ghi dài hơn thì trải rộng hơn. Cách chữa là đo ở một tần số cao hơn tần số gãy.
- Tiếng ù là một tín hiệu từ điện lưới ở $\qty{50}{Hz}$ và các bội số của nó. Trong một phổ của giá trị hiệu dụng trong mỗi khoảng tần số, các khoảng tần số hẹp hơn để nguyên các vạch của nó và hạ nền xuống. Trong một mật độ, nền đứng yên và các vạch nhô cao lên. Nó lọt vào qua ghép từ, ghép điện và vòng đất; một vòng nhỏ, một màn chắn và một đường duy nhất xuống đất ngăn nó lại.
- Một bộ khuếch đại được vẽ thành một bộ khuếch đại lí tưởng với một hiệu điện thế nhiễu $e_\mathrm{n}$ nối tiếp với đầu vào và một dòng điện nhiễu $i_\mathrm{n}$ xuống đất. Với một nguồn $R_\mathrm{s}$, mật độ ở đầu vào là $e_\mathrm{n}^2 + i_\mathrm{n}^2R_\mathrm{s}^2 + 4k_\mathrm{B}TR_\mathrm{s}$. Đầu vào lưỡng cực có $e_\mathrm{n}$ thấp hơn, còn đầu vào hiệu ứng trường có $i_\mathrm{n}$ thấp hơn nhiều.
- Thừa số nhiễu $F$ là nhiễu tổng ở đầu vào chia cho nhiễu Johnson của nguồn ở $T_0 = \qty{290}{K}$; hệ số nhiễu là $10\log_{10}F$. Nó nhỏ nhất ở $R_\mathrm{opt} = e_\mathrm{n}/i_\mathrm{n}$, nơi $F_\mathrm{min} = 1 + e_\mathrm{n}i_\mathrm{n}/(2k_\mathrm{B}T_0)$.
- Các điện trở của một tầng không đảo thêm nhiễu Johnson của $R_\mathrm{f}$ và $R_\mathrm{g}$ mắc song song. Trong một chuỗi, tầng thứ nhất quyết định nhiễu nếu hệ số khuếch đại của nó lớn: $F = F_1 + (F_2 - 1)/G_1$.
- Nhiễu của các điện trở từ $\qty{10}{kΩ}$ tới $\qty{1}{MΩ}$, đo bằng một card âm thanh và một hệ số khuếch đại 1111, cho $k_\mathrm{B}$ trong phạm vi vài phần trăm. Phép hiệu chuẩn card quyết định sai số, và nước đá kiểm tra nhiệt độ.
- Nhiễu bắn của một dòng quang điện trên một tải $R_\mathrm{L}$ cho $e$ từ độ dốc $2eR_\mathrm{L}^2$. So với nhiễu Johnson của cùng điện trở ấy, nó cho $e/k_\mathrm{B}$ mà không cần hiệu chuẩn gì cả.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $S_V$ | mật độ phổ một phía của một hiệu điện thế nhiễu | @sec:nse-describing |
| $S_I$ | mật độ phổ một phía của một dòng điện nhiễu | @sec:nse-describing |
| $\Delta f$ | băng thông của một phép đo nhiễu | @sec:nse-describing |
| $B_\mathrm{n}$ | băng thông nhiễu của một bộ lọc | @sec:nse-describing |
| $k_\mathrm{B}$ | hằng số Boltzmann | @sec:nse-johnson |
| $S_\mathrm{w}$ | phần trắng của một mật độ phổ có nhiễu $1/f$ | @sec:nse-flicker |
| $f_\mathrm{c}$ | tần số gãy của một bộ lọc RC; với nhiễu $1/f$, tần số mà ở đó nó bằng nhiễu trắng | @sec:nse-flicker |
| $e_\mathrm{n}$ | hiệu điện thế nhiễu của một bộ khuếch đại, quy về đầu vào | @sec:nse-amplifiers |
| $i_\mathrm{n}$ | dòng điện nhiễu của một bộ khuếch đại, ở đầu vào | @sec:nse-amplifiers |
| $R_\mathrm{s}$ | điện trở của nguồn ở đầu vào | @sec:nse-amplifiers |
| $R_\mathrm{opt}$ | điện trở nguồn có hệ số nhiễu nhỏ nhất, $e_\mathrm{n}/i_\mathrm{n}$ | @sec:nse-amplifiers |
| $F$ | thừa số nhiễu; $10\log_{10}F$ là hệ số nhiễu | @sec:nse-amplifiers |
| $T_0$ | nhiệt độ chuẩn của hệ số nhiễu, $\qty{290}{K}$ | @sec:nse-amplifiers |
| $R_\mathrm{L}$ | điện trở tải của điốt quang trong bài thực hành nhiễu bắn | @sec:nse-shot-lab |
