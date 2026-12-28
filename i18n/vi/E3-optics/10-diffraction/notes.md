---
title: Ghi chú
source: content/E3-optics/10-diffraction/notes.md
source_hash: "4b041f18"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Francesco Maria Grimaldi cho ánh nắng vào một phòng tối qua một lỗ nhỏ và nhìn bóng của những thanh mảnh. Ông thấy các dải màu ở mép bóng, và cả bên trong bóng. Ông đặt tên hiện tượng là nhiễu xạ, nghĩa là sự bẻ gãy ánh sáng. Tên này có trong một cuốn sách in năm 1665, hai năm sau khi ông mất [@grimaldi1665]. Newton biết các dải này, và ông coi chúng là sự uốn cong của các hạt ánh sáng gần mép.
:::

::: note {for=history}
Năm 1804, Thomas Young giải thích các vân ở mép bóng [@young1804]. Ông coi chúng là giao thoa của ánh sáng đi thẳng với ánh sáng từ mép. Augustin Fresnel đi xa hơn. Năm 1818, ông viết một luận văn dự giải thưởng của Viện Hàn lâm Khoa học Paris. Luận văn cộng các sóng con của mọi điểm của lỗ cùng với pha của chúng [@fresnel1826]. Luận văn tính các vân ở mép tốt đến mức ban giám khảo trao giải cho ông năm 1819. Năm 1882, Gustav Kirchhoff suy ra tổng của Fresnel từ phương trình sóng [@kirchhoff1883].
:::

::: note {for=history}
Năm 1835, George Airy, khi đó là giáo sư ở Cambridge, tính ảnh của một ngôi sao trong kính thiên văn có thấu kính tròn [@airy1835]. Ông cộng chuỗi của tích phân bằng tay để tìm các vân tối. Năm 1879, Lord Rayleigh biến ảnh nhiễu xạ này thành một quy tắc cho hai vạch trong máy quang phổ, và cho hai ngôi sao [@rayleigh1879]. Năm 1873, Ernst Abbe, ở xưởng Zeiss tại Jena, tìm ra giới hạn của kính hiển vi từ ánh sáng mà vật kính thu vào.
:::

::: note {for=history}
Jacques Babinet, một nhà vật lí ở Paris, nghiên cứu các vành màu quanh Mặt Trăng. Năm 1837, ông phát biểu rằng một màn chắn và màn chắn bù với nó cho cùng ảnh nhiễu xạ ở xa ánh sáng đi thẳng [@babinet1837]. Các vành quanh Mặt Trăng sinh ra từ những giọt nước nhỏ trong lớp mây mỏng. Mỗi giọt nước đóng vai trò như một đĩa.
:::

::: note {for=history}
Siméon Denis Poisson là giám khảo của cuộc thi năm 1818. Từ các tổng của Fresnel, ông suy ra một vết sáng ở giữa bóng của một màn chắn tròn. Ông coi đó là bằng chứng rằng lí thuyết sai. François Arago làm phép thử, tìm thấy vết sáng, và viết bản báo cáo trao giải cho Fresnel [@arago1819]. Giacomo Maraldi đã thấy một vết sáng như vậy từ một thế kỉ trước, nhưng không ai hiểu nó.
:::

::: note {for=history}
Năm 1874, Alfred Cornu vẽ hai tích phân Fresnel thành một đường cong, và đọc các vân ở mép từ các dây cung của đường đó [@cornu1874]. Ngày nay đường cong này được gọi là đường xoắn Cornu. Năm 1875, Jacques-Louis Soret chụp ảnh các vành ở bán kính của các đới Fresnel, cứ cách một vành tô đen. Ông dùng chúng để hội tụ ánh sáng [@soret1875]. Sổ ghi chép của Lord Rayleigh cho thấy một bản như vậy từ vài năm trước đó, nhưng ông không công bố.
:::

## Đi tiếp đến đâu

Chương 11 lấy biến đổi Fourier của lỗ làm điểm xuất phát, và xây dựng trên đó quang học của ảnh và của kính lọc. Ảnh nhiễu xạ xa của khe là biến đổi của hàm hình hộp. Chương 12 thêm các khe của cách tử. Mỗi khe cho ảnh nhiễu xạ của @eq:dif-slit, và nhiều khe đặt các vạch sắc nét vào bên trong ảnh đó. Q2 cho electron đi qua các khe và tìm thấy cùng ảnh nhiễu xạ, với bước sóng de Broglie. Cũng các định luật đó đặt ra cỡ của vết sáng nhỏ nhất mà thấu kính cho tia X hay chảo ăng ten vô tuyến tạo ra được.

## Dữ liệu

Các nghiệm của $J_1$ là 3,832; 7,016 và 10,17. Chúng và các đỉnh của các vòng lấy từ chuỗi của $J_1$, do chương trình vẽ hình tính tổng (math3:N23). Cùng chương trình đó tính tích phân số của các ảnh nhiễu xạ. Chương trình tìm được 84 phần trăm ánh sáng bên trong vân tối thứ nhất, và 90 phần trăm giữa hai điểm không thứ nhất của khe. Mọi ảnh nhiễu xạ của chương được tính từ @eq:dif-huygens-fresnel hoặc các dạng trường xa của tổng này, chứ không chụp ảnh. Sợi tóc \qty{70}{\micro m} là một giá trị điển hình. Trong @exr:dif-moon-laser, kính thiên văn đường kính \qty{3.5}{m} và các gương phản xạ góc cỡ \qty{3.8}{cm} là điển hình. Phép đo khoảng cách tới Mặt Trăng bằng laser dùng những kích thước như vậy. Các tích phân Fresnel của @fig:dif-edge lấy từ chuỗi của chúng, do cùng chương trình đó tính tổng. Chương trình tìm được vân sáng nhất của mép ở $w_0 = -1{,}215$, với $1{,}370I_A$. Vết sáng của @fig:dif-poisson bằng chùm sáng không bị chắn trừ đi trường của lỗ, do chương trình cộng từng vành một. Các số đo ở @tbl:dif-lab-gaps là mô phỏng. Chúng được tính từ các góc chính xác cho sợi tóc dày \qty{74}{\micro m} và khe rộng \qty{100}{\micro m}, với sai số ngẫu nhiên \qty{1}{mm} do chương trình rút ra. Độ rộng của tóc người lấy từ một khảo sát trên 823 thanh niên [@loussouarn2016].

## Các sách khác

Hecht [@hecht2017, Chapter 10] trình bày nguyên lí Huygens-Fresnel, nhiễu xạ Fraunhofer và nhiễu xạ Fresnel, và lí thuyết Kirchhoff, với nhiều ảnh chụp ảnh nhiễu xạ thật. Pedrotti, Pedrotti và Pedrotti [@pedrotti2017, Chapters 16 and 18] đưa ra khe, lỗ tròn và tiêu chuẩn Rayleigh, rồi đến trường gần. Saleh và Teich [@saleh2019, Chapter 4] bắt đầu từ biến đổi Fourier, và xét ảnh nhiễu xạ xa như một phần của quang học Fourier.
