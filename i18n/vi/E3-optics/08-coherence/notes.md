---
title: Ghi chú
source: content/E3-optics/08-coherence/notes.md
source_hash: "0d037040"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Michelson dựng giao thoa kế để tìm chuyển động của Trái Đất, rồi sớm chuyển sang nghiên cứu chính ánh sáng. Năm 1891 và 1892, ông dịch chuyển một gương và quan sát các vân của một vạch. Ông ước lượng độ rõ của chúng bằng mắt [@michelson1892]. Từ các đường cong độ rõ này, ông suy ra dạng của các vạch. Ông thấy rằng vạch đỏ của hiđrô là một cặp vạch sát nhau, và vạch lục của thủy ngân là một nhóm vạch. Vạch đỏ của cadmi cho một đường cong trơn, và về sau ông đo mét chuẩn theo bước sóng của vạch này [@michelson1903].
:::

::: note {for=history}
Trong nửa thế kỉ sau Michelson, không ai biến được toàn bộ giao thoa đồ thành phổ. Phép biến đổi cần quá nhiều phép tính. Các máy quang phổ hồng ngoại loại này phổ biến vào những năm 1960 và 1970, nhờ các máy tính nhỏ và biến đổi Fourier nhanh. Năm 1963, Magyar và Mandel ghi được vân từ hai laser hồng ngọc độc lập, bằng ống ảnh và các xung ngắn [@magyar1963]. Các vân của họ dịch chuyển từ xung này sang xung khác, như @sec:coh-wave-trains đã nói.
:::

::: note {for=history}
Năm 1868, Fizeau đề xuất đo các ngôi sao bằng hai lỗ mở đặt trên kính thiên văn. Năm 1891, Michelson thử ý tưởng này với các vệ tinh của Sao Mộc. Năm 1920, ông và Pease gắn một thanh dầm thép có bốn gương lên kính thiên văn 100 inch ở núi Wilson. Ngày 13 tháng 12 năm 1920, các vân của Betelgeuse biến mất khi hai gương ngoài cách nhau 121 inch [@michelson1921]. Đó là phép đo đầu tiên về kích thước của một ngôi sao khác ngoài Mặt Trời. Phương pháp này chờ nửa thế kỉ mới trở lại, với các kính thiên văn riêng rẽ nối với nhau bằng đường trễ.
:::

## Đi tiếp đến đâu

Chương 9 tạo ra vân từ nhiều chùm sáng, và các vân này cho vạch sắc nét hơn hai chùm rất nhiều. Chương 10 trình bày nhiễu xạ của ánh sáng qua lỗ và mép vật, và mô phỏng `fraunhofer` của chương đó vẽ đốm sáng. Chương 11 trình bày biến đổi Fourier của một lỗ mở. Hàm sinc của dải và đường cong Bessel của đĩa là hai trường hợp của một quy tắc, định lí van Cittert và Zernike. Định lí nói rằng độ rõ của vân sau hai lỗ kim là biến đổi Fourier của hình dạng nguồn. Chương 12 đo phổ bằng cách tử, cách thứ hai để tách ánh sáng thành các màu. Q1 giải thích độ rộng của vạch phổ từ thời gian sống của trạng thái kích thích. Chuyển động và va chạm của các nguyên tử cũng làm vạch rộng ra. Q6 giải thích laser hoạt động thế nào và tính kết hợp có ý nghĩa gì với photon. F4 trình bày biến đổi Fourier và quy tắc rằng tín hiệu ngắn có dải tần rộng.

## Dữ liệu

Bước sóng của vạch kép natri trong không khí, \qty{588.995}{nm} và \qty{589.592}{nm}, lấy từ Cơ sở dữ liệu Phổ Nguyên tử của NIST [@kramida2026]. Thời gian sống của trạng thái kích thích của natri, \qty{16.2}{ns}, cũng lấy từ đó. Thời gian sống là nghịch đảo của tốc độ phân rã trong cơ sở dữ liệu, $\qty{6.16e7}{s^{-1}}$. Các vạch vàng của thủy ngân lấy từ cùng nguồn. Độ rộng của các LED, các laser và kính lọc ở @tbl:coh-sources là giá trị điển hình từ bảng thông số, đã làm tròn. Chúng không phải số đo của một thiết bị. Các hình sau là mô phỏng: các bước nhảy pha ở @fig:coh-wave-train, sự mờ dần ở @fig:coh-fade, các vân của hai nguồn ở @fig:coh-two-sources và giao thoa đồ ở @fig:coh-interferogram. Các vân của vạch kép natri ở @fig:coh-doublet được tính từ hai bước sóng với hai vạch bằng nhau. Các đường cong độ rõ của Michelson không được tái hiện ở đây dưới dạng dữ liệu. Các góc ở @tbl:coh-widths được tính từ kích thước và khoảng cách cho ở đó. Góc của Betelgeuse và chi tiết của giao thoa kế sao lấy từ bài báo của Michelson và Pease [@michelson1921]. Khoảng cách \qty{168}{pc} và bán kính 764 lần bán kính Mặt Trời lấy từ các mô hình hiện đại của ngôi sao này [@joyce2020]. Đốm sáng ở @fig:coh-speckle và các số đọc của bài thực hành ở @tbl:coh-lab-led và @tbl:coh-lab-laser là mô phỏng.

## Các sách khác

Hecht [@hecht2017, Chapter 12] trình bày sự kết hợp bằng cùng các đoàn sóng và độ kết hợp. Pedrotti, Pedrotti và Pedrotti [@pedrotti2017, Chapter 9] đưa ra thời gian kết hợp và độ dài kết hợp của các nguồn thực. Michelson mô tả các đường cong độ rõ của ông và mét trong chính các bài giảng của ông, có thể đọc miễn phí [@michelson1903]. Bài báo của Michelson và Pease về Betelgeuse ngắn và có thể đọc miễn phí, kèm hình vẽ giao thoa kế [@michelson1921].
