---
title: Ghi chú
source: content/E4-electrodynamics/02-multipoles/notes.md
source_hash: "1552bbc0"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Năm 1912, Peter Debye đưa ra ý tưởng rằng một số phân tử mang sẵn một mômen lưỡng cực cố định, và điều đó giải thích vì sao độ điện thẩm của một số chất khí giảm khi bị đun nóng, còn của các chất khí khác thì không [@debye1912b]. Đơn vị của mômen phân tử, debye, bằng \qty{3.336e-30}{C.m}, được đặt theo tên ông. Mômen của nước, 1,855 debye, về sau được đo từ độ dịch các vạch vi ba của nó trong điện trường [@clough1973].
:::

::: note {for=history}
Năm 1935, Hermann Schüler và Theodor Schmidt đo cấu trúc tách tinh tế của các vạch phổ europi. Những vạch mà mômen từ của hạt nhân lẽ ra phải xếp cách đều nhau lại không cách đều [@schuler1935]. Họ lần ra nguyên nhân của độ dịch là một hạt nhân không tròn, có mômen tứ cực điện, mômen tứ cực đầu tiên được tìm thấy. Một bài báo thứ hai tìm thấy điều tương tự ở cassiopeium, tên mà ở Đức hồi đó người ta dùng để gọi luteti, với một mômen lớn hơn nhiều [@schuler1935b].
:::

::: note {for=history}
Tứ cực của deuteron được tìm thấy năm 1939 trong phòng thí nghiệm của Isidor Rabi, trong phổ vô tuyến của các chùm phân tử đơteri. Các vạch ứng với spin của deuteron bị dịch đi bởi gradien của trường do các electron trong phân tử tạo ra. Mômen nhỏ, nhưng không bằng không. Một lực chỉ phụ thuộc vào khoảng cách giữa proton và neutron sẽ cho một deuteron tròn. Vậy kết quả ấy cho thấy lực hạt nhân còn phụ thuộc vào hướng của các spin [@krane1988].
:::

::: note {for=history}
Một phân tử không có lưỡng cực rất khó đo, vì điện trường đều không làm nó quay. Buckingham đề xuất dùng một gradien điện trường. Khí cacbon điôxit trong một gradien xếp hàng một chút, và ánh sáng đi qua nó truyền với tốc độ hơi khác nhau ứng với hai hướng của điện trường trong sóng ánh sáng. Năm 1963, Buckingham và Disch đo hiện tượng lưỡng chiết này và tìm ra giá trị đầu tiên của một tứ cực phân tử [@buckingham1963]. Các phép đo sau này bằng cùng phương pháp cho giá trị nằm trong sai số của họ [@chetty2011].
:::

::: note {for=history}
Năm 1944, ở Leiden khi đó đang bị chiếm đóng, Hendrik van de Hulst tính ra rằng sự lật spin của electron trong nguyên tử hydro phải cho một vạch vô tuyến ở \qty{21}{cm}. Ông thấy rằng khí lạnh giữa các vì sao có thể được quan sát qua vạch đó [@vandehulst1945]. Harold Ewen và Edward Purcell tìm thấy vạch này ở Harvard vào tháng 3 năm 1951, bằng một anten loa dựng trên bậu cửa sổ [@ewen1951]. Vài tuần sau, Lex Muller và Jan Oort tìm thấy nó ở Hà Lan và dùng dịch chuyển Doppler của nó để vẽ bản đồ chuyển động quay của Ngân Hà [@muller1951]. Tần số của vạch do số hạng tiếp xúc của @eq:mpl-contact quyết định, tức phần của trường lưỡng cực không có mặt trong trường xa.
:::

::: note {for=history}
Vào thế kỉ thứ hai trước Công nguyên, Hipparchus nhận thấy các vì sao đã dịch đi khoảng hai độ so với các điểm phân kể từ những ghi chép của Timocharis, khoảng 150 năm trước đó. Newton giải thích sự dịch chuyển này trong *Principia* là do lực kéo của Mặt Trời và Mặt Trăng lên chỗ phình của Trái Đất đang tự quay. Giá trị hiện đại, 50,288 giây cung mỗi năm, là một phần của mô hình tuế sai được Hiệp hội Thiên văn Quốc tế thông qua năm 2006 [@capitaine2003].
:::

## Đi tiếp đến đâu

Chương 3 cộng các lưỡng cực của các phân tử trong một vật thành vectơ phân cực, và hơi nước của @exr:mpl-steam trở thành một chất điện môi. Bức xạ ở Chương 9 là một chuỗi cùng loại, với lưỡng cực đứng đầu và tứ cực tiếp theo, và các quy tắc lọc lựa của nguyên tử trong các tập về lượng tử đếm đúng $2\ell + 1$ mômen ấy. Tứ cực của hạt nhân trở lại trong các tập về vật lí hạt nhân, nơi hình dạng của hạt nhân quyết định các mức quay của nó.

## Dữ liệu

Các hằng số lấy từ `constants.yaml` (CODATA 2022). Mômen của nước, \qty{6.19e-30}{C.m}, là mômen của phân tử tự do [@clough1973], và các liên kết dài \qty{95.8}{pm} hợp với nhau góc $104{,}5°$ cũng là của phân tử tự do [@hoy1979]. Tứ cực của cacbon điôxit là giá trị của Chetty và Couling, với liên kết dài \qty{116.0}{pm}. Các mômen hạt nhân lấy từ bảng của Stone [@stone2021]: $^{175}\mathrm{Lu}$ \qty{+3.49}{b}, $^{17}\mathrm{O}$ khoảng \qty{-0.026}{b}; deuteron là \qty{0.286}{fm^2}. Bán kính hạt nhân lấy bằng $\qty{1.2}{fm}\times A^{1/3}$. Các nam châm đĩa ở phần mở đầu làm bằng neodymi, đường kính \qty{10}{mm}, dày \qty{3}{mm}, có mômen \qty{0.244}{A.m^2}. Các số đọc là giá trị tính bằng công thức lưỡng cực với mômen ấy, làm tròn như điện thoại hiển thị. Mômen của electron và của proton trong @ex:mpl-hydrogen là các giá trị CODATA, và vạch đo được là của Gould [@gould1994]. Khoảng tách của muonium là của Liu và cộng sự [@liu1999]. Độ dẹt động lực $H$ và tốc độ tự quay của Trái Đất lấy từ Quy ước IERS [@petit2010]. Các số đọc của bài thực hành được mô phỏng từ từ trường chính xác của các đĩa được từ hoá đều, như bài thực hành đã nói, và các phép khớp là bình phương tối thiểu có trọng số [@taylor1997].

## Các sách khác

Griffiths [@griffiths2017, Chương 3] trình bày chuỗi đa cực của thế cùng với lưỡng cực và trường của nó, ở mức của chương này, với nhiều bài tập. Purcell và Morin [@purcell2013, Chương 2 và 10] trình bày trường của lưỡng cực bằng các đường sức, cùng mômen lực và lực tác dụng lên nó. Jackson [@jackson1999, Chương 4] đặt các mômen Descartes và mômen cầu cạnh nhau, có năng lượng trong trường ngoài và tứ cực của hạt nhân, với cách chuẩn hoá $Q_{ij}$ của riêng ông. Mục 5.6 của ông có lưỡng cực từ, trường trung bình trên một quả cầu và số hạng tiếp xúc siêu tinh tế. Griffiths [@griffiths2017, Chương 5] trình bày thế vectơ của một vòng dây và số hạng lưỡng cực của nó. Krane [@krane1988, Chương 3] trình bày các mômen hạt nhân và hình dạng của hạt nhân. Các hàm điều hoà cầu và định lí cộng có trong math3:N23.
