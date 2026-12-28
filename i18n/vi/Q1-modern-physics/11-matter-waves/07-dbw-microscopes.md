---
title: Kính hiển vi điện tử
source: content/Q1-modern-physics/11-matter-waves/07-dbw-microscopes.md
source_hash: "e7a57b35"
translator: agent
reviewed_by: ""
---

Kính hiển vi dùng ánh sáng không thể cho thấy chi tiết nhỏ hơn nhiều so với nửa bước sóng của ánh sáng. Electron có năng lượng vài trăm kilôvôn có bước sóng ngắn hơn tới hơn $10^5$ lần. Mục này cho thấy thấu kính từ tạo ảnh bằng electron như thế nào, điều gì giới hạn độ chi tiết, và ngày nay người ta nhìn thấy protein đông lạnh tới từng nguyên tử ra sao.

## Giới hạn của ánh sáng

Năm 1873, Ernst Abbe chỉ ra rằng chi tiết nhỏ nhất mà một vật kính cho thấy chỉ phụ thuộc vào bước sóng và vào nón ánh sáng mà vật kính thu nhận [@abbe1873]. E3 viết giới hạn này theo dạng của Rayleigh (@sec:opi-resolution). Hai điểm phát sáng độc lập được thấy tách rời khi chúng cách nhau ít nhất
$$
d_\mathrm{min} = \frac{0.61\,\lambda}{\mathrm{NA}}
$$
(@eq:opi-microscope-limit). Ở đây $\mathrm{NA} = n\sin\alpha$ là khẩu độ số, với $\alpha$ là nửa góc của nón và $n$ là chiết suất của môi trường trước vật kính (@eq:opi-na). Quy tắc này đúng cho một vật kính không có quang sai. Hệ số $0{,}61$ đến từ tiêu chuẩn Rayleigh, tiêu chuẩn cho biết khi nào hai vết nhòe được coi là tách rời.

Với ánh sáng lục, $\lambda = \qty{550}{nm}$, và vật kính dầu tốt nhất, $\mathrm{NA} = 1{,}4$, giới hạn là $d_\mathrm{min} = \qty{0.24}{\micro m}$. Một virus rộng chừng $\qty{0.1}{\micro m}$, một protein vài nanômét, còn các nguyên tử trong tinh thể cách nhau từ $0{,}1$ đến $\qty{0.3}{nm}$. Phóng đại thêm chỉ làm vết nhòe to ra. Muốn giới hạn nhỏ hơn thì cần bước sóng ngắn hơn. Ánh sáng tử ngoại chỉ lợi được hai lần, còn tia X thì không có thấu kính tốt.

## Thấu kính cho electron

Từ trường làm cong đường đi của electron đang chuyển động. Một cuộn dây ngắn bọc trong sắt, có một khe hẹp ở mặt trong, tạo ra từ trường bẻ đường đi của electron về phía trục. Nó hội tụ một chùm electron như thấu kính thuỷ tinh hội tụ ánh sáng, và tiêu cự của nó thay đổi theo dòng điện trong cuộn dây. Năm 1932, Max Knoll và Ernst Ruska ở Berlin mô tả chiếc kính hiển vi đầu tiên làm từ những thấu kính như vậy [@knoll1932]. Đó là chiếc **kính hiển vi điện tử** đầu tiên. Ruska nhận một phần giải Nobel Vật lí năm 1986 cho công trình này.

Trong kính hiển vi điện tử truyền qua, chùm tia đi xuyên qua mẫu, @fig:dbw-tem. Một súng ở đỉnh tăng tốc electron qua hiệu điện thế 100 đến $\qty{300}{kV}$. Thấu kính tụ quang làm cho chùm rọi song song lên mẫu. Vật kính tạo ảnh phóng đại thứ nhất, và thấu kính chiếu phóng đại nó thêm lần nữa lên một màn hay một buồng chụp. Không khí chặn electron, nên cả cột được giữ trong chân không. Vật chất dày cũng chặn chúng, nên mẫu phải mỏng hơn khoảng $\qty{100}{nm}$.

::: figure fig:dbw-tem {fig=q1-11-tem width=0.9}
Kính hiển vi điện tử truyền qua, không theo tỉ lệ. Mỗi thấu kính từ được vẽ bằng mặt cắt của cuộn dây. Vật kính thu nhận các electron từ một điểm của mẫu trong nửa góc $\alpha$.
:::

Ở $\qty{300}{kV}$, bước sóng là $\qty{1.969}{pm}$, có kể đến hiệu chỉnh tương đối tính (@ex:dbw-300kv). @fig:dbw-tem-wavelength cho thấy bước sóng giảm theo hiệu điện thế ra sao. Nếu bỏ hiệu chỉnh, quy tắc đơn giản $\lambda \propto 1/\sqrt{V}$ cho kết quả dài hơn 5 phần trăm ở $\qty{100}{kV}$ và 14 phần trăm ở $\qty{300}{kV}$.

::: figure fig:dbw-tem-wavelength {fig=q1-11-tem-wavelength width=1}
Bước sóng của electron theo hiệu điện thế tăng tốc, tính từ @eq:dbw-relativistic (nét liền) và khi bỏ hiệu chỉnh tương đối tính (nét đứt). Các chấm đánh dấu 100, 200 và $\qty{300}{kV}$, những hiệu điện thế thường dùng của kính hiển vi truyền qua.
:::

::: example ex:dbw-tem-limit (Giới hạn của kính hiển vi ở 300 kV)
Vật kính của một kính hiển vi ở $\qty{300}{kV}$ thu nhận electron trong góc $\alpha = \qty{10}{mrad}$. Tìm giới hạn theo @eq:opi-microscope-limit và so sánh với vật kính dầu ở $\qty{550}{nm}$.

Trong chân không $n = 1$, và với góc nhỏ $\sin\alpha \approx \alpha$, nên $\mathrm{NA} = 0{,}010$. Khi đó
$$
d_\mathrm{min} = \frac{0.61 \times \qty{1.969}{pm}}{0.010} = \qty{0.120}{nm}.
$$
Đó là cỡ khoảng cách giữa các nguyên tử. Kính hiển vi quang học chỉ đạt $\qty{0.24}{\micro m}$, lớn hơn 2000 lần. Quy tắc này giả thiết các điểm phát sáng độc lập. Các nguyên tử của mẫu cùng tán xạ một sóng electron, nên kết quả chỉ cho bậc độ lớn, không phải một giới hạn chính xác.
:::

Tại sao góc lại nhỏ như vậy, trong khi vật kính thuỷ tinh nhận được nón tới $70^\circ$? Thấu kính từ hội tụ các tia xa trục mạnh hơn các tia gần trục. Đó là quang sai cầu, và với thấu kính từ thì không thể khử nó bằng cách ghép các thấu kính tròn. Một lỗ chắn nhỏ chỉ giữ lại các tia gần trục, nhưng phải trả giá bằng nhiễu xạ mạnh hơn. Điểm cân bằng tốt nhất nằm gần $\qty{10}{mrad}$. Từ cuối những năm 1990, các bộ hiệu chỉnh gồm nhiều thấu kính không tròn đã khử được quang sai này. Với một bộ như thế, Rolf Erni và các cộng sự đã thấy các cột nguyên tử trong gecmani cách nhau chỉ $\qty{47}{pm}$ [@erni2009].

## Protein đông lạnh

Protein được tạo từ các nguyên tử nhẹ, và chùm tia làm hỏng nó. Nó còn bị khô trong chân không. Kính hiển vi điện tử đông lạnh giải quyết cả hai vấn đề. Một lớp dung dịch mỏng được làm đông nhanh đến mức nước hoá thành thuỷ tinh chứ không thành tinh thể nước đá. Các phân tử nằm trong đó theo mọi hướng. Mỗi ảnh dùng rất ít electron nên mờ và nhiều nhiễu. Máy tính tìm hướng của từng phân tử và ghép nhiều nghìn ảnh thành một bản đồ ba chiều. Jacques Dubochet, Joachim Frank và Richard Henderson cùng nhận giải Nobel Hoá học năm 2017 cho phương pháp này.

Những buồng chụp đếm được từng electron ra đời quanh năm 2012 và làm các bản đồ nét hơn, từ cỡ một nanômét xuống vài phần mười nanômét [@kuhlbrandt2014]. Năm 2020, Takanori Nakane và các cộng sự đạt $\qty{0.122}{nm}$ với protein apoferritin, từ 363 126 ảnh của từng phân tử riêng lẻ [@nakane2020]. Cùng lúc đó, một nhóm thứ hai cũng đạt mức này [@yip2020]. Trong những bản đồ như vậy, từng nguyên tử hiđrô hiện ra. Mỗi ảnh được dựng từ từng electron, mỗi electron rơi vào một điểm, như các vân của Tonomura (@sec:dbw-one-at-a-time).

::: check chk:dbw-microscopes
1. Tại sao không kính hiển vi nào dùng ánh sáng nhìn thấy lại cho thấy được các nguyên tử của tinh thể?
2. Bước sóng của electron $\qty{300}{kV}$ ngắn hơn ánh sáng lục $\qty{550}{nm}$ bao nhiêu lần?
3. Tại sao kính hiển vi điện tử cần chân không và một mẫu mỏng?
:::
