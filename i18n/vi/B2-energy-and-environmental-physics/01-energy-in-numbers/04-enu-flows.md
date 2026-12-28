---
title: Các dòng năng lượng của một quốc gia
source: content/B2-energy-and-environmental-physics/01-energy-in-numbers/04-enu-flows.md
source_hash: "d033553f"
translator: agent
reviewed_by: ""
---

@sec:enu-primary-final đã lần theo một kilôoát giờ dọc một chuỗi. Một quốc gia có rất nhiều chuỗi cùng lúc. Than, dầu, khí và củi đi vào, rồi rẽ nhánh tới nhà máy điện, nhà máy lọc dầu, động cơ và bếp. Mục này lần theo tất cả các nhánh ấy của Việt Nam trong một năm, dựa trên cân bằng năng lượng chính thức của cả nước.

## Cân bằng năng lượng của một quốc gia

Mỗi năm, cơ quan thống kê của một nước lập một bảng lớn về năng lượng của nước mình. Liên Hợp Quốc tập hợp các bảng này trong một cuốn sách, theo cùng một mẫu cho mọi nước [@unsd2025balances].

::: definition def:enu-balance (Cân bằng năng lượng quốc gia)
**Bảng cân bằng năng lượng quốc gia** của một nước ghi toàn bộ năng lượng của nước đó trong một năm. Mỗi cột là một dạng năng lượng: than, dầu, khí, sinh khối, điện và nhiệt. Các hàng ghi phần cung, đầu vào và đầu ra của từng khâu biến đổi, phần tự dùng và tổn thất của ngành năng lượng, và tiêu thụ cuối cùng theo từng khu vực.
:::

Phần cung là năng lượng mà nước đó sản xuất, cộng nhập khẩu, trừ xuất khẩu và nhiên liệu của tàu thuỷ, máy bay chạy tuyến quốc tế, cộng phần lấy ra từ kho dự trữ. Với Việt Nam năm 2023, tổng cung năng lượng là $\qty{1219.3}{TW h}$, tính theo hàm lượng năng lượng vật lí [@unsd2025balances]. Con số này gồm $\qty{108.2}{TW h}$ củi và sinh khối khác, phần mà số liệu ở @sec:enu-one-person không tính. Bảng và các tổng của nó được lưu trong bộ dữ liệu data/B2/vietnam-balance.

## Năng lượng cuối cùng theo khu vực

Tiêu thụ cuối cùng của Việt Nam năm 2023 là $\qty{857.6}{TW h}$. Trong đó $\qty{31.0}{TW h}$ hoàn toàn không bị đốt. Dầu và khí được dùng làm nhựa, phân bón và nhựa đường, và bảng gọi phần này là sử dụng phi năng lượng. Phần còn lại, $\qty{826.6}{TW h}$, là năng lượng cuối cùng của cả nước.

::: figure fig:enu-sectors {fig=b2-01-sectors width=0.92}
Năng lượng cuối cùng của Việt Nam năm 2023 theo khu vực và theo dạng năng lượng, đơn vị TW h [@unsd2025balances]. "Khác" gộp nông, lâm nghiệp và thuỷ sản, thương mại và dịch vụ công, và các hộ tiêu thụ khác. Không tính $\qty{31.0}{TW h}$ dầu và khí dùng làm nhựa, phân bón và nhựa đường.
:::

@fig:enu-sectors chia năng lượng cuối cùng theo khu vực. Công nghiệp dùng $\qty{444.5}{TW h}$, tức $53{,}8\,\%$, và một nửa số đó là than. Giao thông dùng $\qty{178.2}{TW h}$, tức $21{,}6\,\%$, gần như toàn bộ là dầu. Hộ gia đình dùng $\qty{123.5}{TW h}$, tức $14{,}9\,\%$, và các khu vực khác dùng $\qty{80.5}{TW h}$, tức $9{,}7\,\%$. Điện chiếm $\qty{252.0}{TW h}$, hay $30{,}5\,\%$ năng lượng cuối cùng.

## Giản đồ Sankey của Việt Nam

Giản đồ Sankey vẽ mỗi dòng năng lượng thành một dải có bề rộng bằng năng lượng mà nó mang (S15, @sec:cen-energy-forms). @fig:enu-sankey vẽ cân bằng năng lượng của Việt Nam theo cách này. Bên trái là các nguồn. Bên phải là tiêu thụ cuối cùng theo khu vực, với các dải điện màu tím.

::: figure fig:enu-sankey {fig=b2-01-sankey width=1}
Giản đồ Sankey của Việt Nam năm 2023, vẽ đúng tỉ lệ theo cân bằng năng lượng [@unsd2025balances]. Nút phát điện gồm các nhà máy điện và điện từ nước, gió và mặt trời. Các dải xám rẽ lên hoặc rẽ xuống là năng lượng thải bỏ. Phần ròng của các khâu biến đổi khác gộp nhà máy lọc dầu, lò luyện cốc và chênh lệch thống kê.
:::

Hai nút tách các nguồn ra. Nút phát điện nhận nhiên liệu của các nhà máy điện, $\qty{471.2}{TW h}$, và điện từ đập thuỷ điện, gió và nắng, $\qty{119.5}{TW h}$. Phần nhiên liệu dùng trực tiếp, $\qty{625.1}{TW h}$, đi tới động cơ, lò nung và bếp. Lưới điện nhận điện của nút phát điện và $\qty{3.5}{TW h}$ điện nhập khẩu. Nó cấp $\qty{252.0}{TW h}$ cho người dùng.

Phần lớn năng lượng rời khỏi hình vẽ đi lên từ các nhà máy điện. Một nhà máy nhiệt điện than chỉ biến được khoảng một phần ba nhiên liệu thành điện, và Chương 4 giải thích vì sao. Phần còn lại thoát đi theo nước ấm và khói thải ấm.

::: definition def:enu-rejected (Năng lượng thải bỏ)
**Năng lượng thải bỏ** của một khâu biến đổi là phần đầu vào thoát ra môi trường xung quanh dưới dạng nhiệt và không phục vụ người dùng nào. Nó không mất đi; nó làm ấm không khí, sông ngòi và biển.
:::

## Mỗi nút bảo toàn năng lượng

Một nút của giản đồ Sankey là chỗ năng lượng được biến đổi hoặc được chia ra. Năng lượng được bảo toàn (S15, @sec:cen-energy-forms), nên trong một năm, mọi thứ đi vào một nút cũng đi ra khỏi nút đó,
$$ \sum E_\text{in} = \sum E_\text{out} . $$ {#eq:enu-node}
Với các nhà máy điện, các dòng ra là điện và năng lượng thải bỏ. @fig:enu-node vẽ nút này.

::: example ex:enu-node (Các nhà máy điện của Việt Nam)
Năm 2023, các nhà máy điện đốt nhiên liệu của Việt Nam đã đốt $\qty{397.3}{TW h}$ than, $\qty{7.4}{TW h}$ dầu, $\qty{52.9}{TW h}$ khí và $\qty{13.6}{TW h}$ sinh khối. Chúng phát ra $\qty{154.6}{TW h}$ điện [@unsd2025balances]. Hãy tìm năng lượng thải bỏ và hiệu suất chung của các nhà máy điện đốt nhiên liệu.

*Ước lượng.* Các nhiên liệu cộng lại gần 470, và khoảng một phần ba số đó là gần 155. Vậy khoảng hai phần ba, chừng 300, phải bị thải bỏ.

*Lời giải.* Dòng vào là
$$ E_\text{in} = 397.3 + 7.4 + 52.9 + 13.6 = \qty{471.2}{TW h} . $$
Theo @eq:enu-node, năng lượng thải bỏ là $\qty{471.2}{TW h} - \qty{154.6}{TW h} = \qty{316.6}{TW h}$. Theo @eq:pwr-efficiency, hiệu suất là
$$ \eta = \frac{154.6}{471.2} = 0.328 . $$

*Kiểm tra.* Nhà máy than mô hình ở @ex:enu-chain có $\eta = 0{,}38$. Các nhà máy thật có hiệu suất thấp hơn; Chương 4 cho thấy hiệu suất của một nhà máy phụ thuộc vào thiết kế và mức tải của nó. Than chiếm $397{,}3/471{,}2 = 84\,\%$ nhiên liệu, nên cả hệ thống hoạt động giống các tổ máy than của nó.
:::

::: figure fig:enu-node {fig=b2-01-node width=0.8 interactive=enu-sankey}
Nút của các nhà máy điện đốt nhiên liệu của Việt Nam năm 2023, vẽ đúng tỉ lệ, đơn vị TW h [@unsd2025balances]. Bốn loại nhiên liệu đi vào từ bên trái, tổng cộng $\qty{471.2}{TW h}$. Điện đi ra bên phải, $\qty{154.6}{TW h}$, và $\qty{316.6}{TW h}$ năng lượng thải bỏ rẽ lên. Hai dòng ra cộng lại bằng dòng vào. Trong hình động, một thanh trượt đặt hiệu suất. Nó bắt đầu ở $154{,}6/471{,}2 = 0{,}3281$.
:::

Giả sử các nhà máy có một hiệu suất khác và vẫn phát ra $\qty{154.6}{TW h}$. Khi đó nhiên liệu sẽ là $\qty{154.6}{TW h}/\eta$. Với hiệu suất $45\,\%$, các nhà máy sẽ đốt $\qty{343.6}{TW h}$ và thải bỏ $\qty{189.0}{TW h}$, ít hơn năm 2023 là $\qty{127.6}{TW h}$.

Lưới điện cũng là một nút. Nó nhận $274{,}1 + 3{,}5 = \qty{277.6}{TW h}$ và cấp $\qty{252.0}{TW h}$ cho người dùng. Phần $\qty{25.6}{TW h}$ còn lại là điện tự dùng của các nhà máy, $\qty{7.52}{TW h}$, và tổn thất trên đường dây và máy biến áp, $\qty{18.04}{TW h}$. Tổn thất đó bằng $18{,}04/277{,}6 = 6{,}5\,\%$ lượng điện, gần với 6 phần trăm của lưới điện mô hình ở @ex:enu-chain.

Vậy năng lượng thải bỏ trước khi tới người dùng là $316{,}6 + 25{,}6 + 19{,}5 = \qty{361.7}{TW h}$, hay $29{,}7\,\%$ tổng cung. Số hạng cuối là phần ròng của nhiều hàng. Nhà máy lọc dầu thải bỏ $\qty{13.1}{TW h}$, và các khâu biến đổi sinh khối khác, như đốt than củi, thải bỏ $\qty{15.0}{TW h}$. Bảng cũng ghi một chênh lệch thống kê $\qty{30.2}{TW h}$, là năng lượng được cung cấp nhưng không thấy ở mục sử dụng nào. Ngược lại, các lò luyện cốc ghi $\qty{38.5}{TW h}$ than cốc làm ra mà không cần chút than nào. Nhiều khả năng than của chúng đã được tính vào tiêu thụ cuối cùng của công nghiệp. Một khâu biến đổi thật không thể tạo ra năng lượng, nên phần tăng này là đặc điểm của bảng số liệu, không phải của lò cốc.

## Hai phần ba bị thải bỏ

Người dùng cũng thải bỏ năng lượng. Động cơ ô tô biến khoảng một phần năm nhiên liệu thành chuyển động, và lò nung của nhà máy mất nhiệt qua thành lò và ống khói. Phòng thí nghiệm Quốc gia Lawrence Livermore mỗi năm vẽ năng lượng của Hoa Kỳ kèm các tổn thất này ở người dùng [@llnl2026flow]. Họ lấy hiệu suất của người dùng là $65\,\%$ cho hộ gia đình và thương mại, $49\,\%$ cho công nghiệp và $21\,\%$ cho giao thông.

::: figure fig:enu-llnl {fig=b2-01-llnl width=0.9}
Năng lượng của Hoa Kỳ năm 2024, vẽ lại ở dạng đơn giản hơn từ biểu đồ của Phòng thí nghiệm Quốc gia Lawrence Livermore và Bộ Năng lượng Hoa Kỳ, đơn vị quad (1 quad bằng $\qty{1.055}{EJ}$) [@llnl2026flow]. Mỗi thanh chia đầu vào của một khu vực thành dịch vụ năng lượng và năng lượng thải bỏ. Điện được tính cả ở khâu phát điện lẫn ở các khu vực dùng điện, nên chỉ thanh trên cùng là toàn bộ đất nước.
:::

@fig:enu-llnl cho thấy kết quả của năm 2024. Trong 94,6 quad, khoảng $\qty{100}{EJ}$, biểu đồ ghi 62,27 quad là thải bỏ và 32,34 quad là dịch vụ năng lượng. Tức là $65{,}8\,\%$ bị thải bỏ, hai phần ba. Giao thông thải bỏ nhiều nhất, 22,35 quad trong 28,29 quad của nó, tiếp đến là phát điện, 19,21 quad. @exr:enu-useful-vn áp dụng các hiệu suất này cho Việt Nam.

## Những gì giản đồ Sankey không cho thấy

Giản đồ Sankey của một năm là tổng trong cả năm. Nó không cho biết năng lượng chảy vào lúc nào. Lưới điện Việt Nam phải đáp ứng đỉnh tải của một buổi chiều nóng, không phải mức trung bình, và Chương 10 sẽ trở lại chuyện này. Nó không cho biết năng lượng chảy tới đâu. Nhiều nhà máy than và đập thuỷ điện nằm xa những ngôi nhà mà chúng cấp điện, ở cuối những đường dây dài. Nó cũng không cho biết năng lượng tốn bao nhiêu tiền, hay mỗi dải thải ra bao nhiêu cacbon điôxit. Chương 3 và Chương 13 sẽ bàn những câu hỏi đó.

::: check chk:enu-flows
1. Một nút của giản đồ Sankey có dòng vào $\qty{80}{TW h}$ và hai dòng ra. Một dòng ra là $\qty{52}{TW h}$. Hãy tìm dòng ra kia.
2. Giải thích vì sao năng lượng cuối cùng của Việt Nam năm 2023 nhỏ hơn tổng cung năng lượng.
3. Từ @fig:enu-sectors, hãy nêu khu vực dùng nhiều điện nhất và khu vực gần như không dùng điện.
4. Giải thích vì sao các lò luyện cốc trong bảng cân bằng có vẻ tạo ra năng lượng, và vì sao một khâu biến đổi thật thì không thể.
:::
