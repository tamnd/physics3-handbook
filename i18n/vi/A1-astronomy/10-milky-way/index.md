---
title: Ngân Hà
source: content/A1-astronomy/10-milky-way/index.md
source_hash: bc7e64ba
translator: agent:m1ch08
reviewed_by: ""
---

::: figure fig:mwy-opening {fig=a1-10-opening width=0.8}
Ngân Hà phía trên những bậc thang của kính VLT ở Paranal, Chile, với một người đứng trên bục ở trên cùng. Đường mảnh màu tối ở phía trên bên phải là chùm tia laser của một kính thiên văn. Ảnh được vẽ dạng âm bản, bầu trời sáng còn các ngôi sao tối. Ảnh: F. Millour/ESO [@eso2025stairs].
:::

Hãy ra ngoài vào một đêm quang đầu tháng 8, xa ánh đèn của thị trấn, và cho mắt hai mươi phút để thích nghi với bóng tối. Khoảng chín giờ tối, hình ấm trà của chòm Nhân Mã đứng thấp ở phía nam. Một dải sáng nhạt nhô lên từ đó, leo qua chòm Thiên Ưng và vắt ngang bầu trời tới chòm Thiên Nga ở phía đông bắc. Đó là Ngân Hà. Qua ống nhòm, dải sáng vỡ ra thành các ngôi sao, nhiều hơn bạn có thể đếm, với những vệt tối xen giữa. Ngày nay nhiều người chưa bao giờ thấy nó. Ánh đèn của các đô thị che nó khỏi mắt hơn một phần ba nhân loại [@falchi2016].

Dải sáng ấy là **thiên hà** của chúng ta, **Ngân Hà**, một đĩa gồm sao, khí và bụi, nhìn từ bên trong. Câu hỏi của chương này là: Mặt Trời ở đâu trong thiên hà? Phải mất gần 150 năm mới trả lời được, từ những phép đếm sao năm 1785 đến bụi năm 1930. Các nhà thiên văn đếm sao theo mọi hướng, và hai lần họ đặt Mặt Trời gần tâm của đĩa. Cả hai lần họ đều sai, và lí do là bụi, thứ che phần lớn đĩa khỏi mắt chúng ta.

@sec:mwy-band-of-light theo những phép đếm sao đó, từ Galileo đến Kapteyn. @sec:mwy-dust cho thấy bụi làm mờ và làm đỏ ánh sáng sao như thế nào, và Trumpler đã tìm ra nó năm 1930 ra sao. @sec:mwy-globular-clusters theo các cụm sao cầu của Shapley đến một tâm ở rất xa trong chòm Nhân Mã, và cho kích thước cùng hình dạng của thiên hà ngày nay. @sec:mwy-rotation đo xem Mặt Trời đi quanh tâm đó nhanh đến đâu, và khí ở các bán kính khác đi nhanh đến đâu. @sec:mwy-dark-matter cân thiên hà từ chuyển động quay của nó và tìm thấy nhiều khối lượng hơn những gì ánh sáng cho thấy. @sec:mwy-centre cân lỗ đen ở tâm thiên hà từ quỹ đạo của một ngôi sao, và @sec:mwy-s2-lab để bạn tự làm điều đó từ dữ liệu.

## Mục tiêu

Sau chương này, bạn có thể:

- giải thích dải Ngân Hà là đĩa của thiên hà chúng ta nhìn từ bên trong, và nói vì sao năm 1922 các phép đếm sao đặt Mặt Trời gần tâm;
- giải thích bụi làm mờ và làm đỏ ánh sáng sao thế nào, và hiệu chỉnh một khoảng cách cho bụi;
- theo các cụm sao cầu của Shapley đến khoảng cách của tâm, và cho kích thước cùng hình dạng của thiên hà ngày nay;
- tìm tốc độ của Mặt Trời quanh tâm, và đọc một đường cong quay từ vạch 21 cm của hiđrô;
- tìm khối lượng bên trong quỹ đạo của Mặt Trời từ tốc độ tròn của nó, bằng công thức của M1;
- nói vì sao phần ngoài phẳng của đường cong quay gợi ý về vật chất tối;
- cân lỗ đen ở tâm thiên hà từ quỹ đạo của ngôi sao S2.

## Bạn đã sẵn sàng chưa?

Chương này dùng cấp sao của Chương 4, môđun khoảng cách của Chương 6 và dịch chuyển Doppler của Chương 5. Từ M1, chương lấy tốc độ trên quỹ đạo tròn và định luật thứ ba của Kepler. Hãy thử trả lời các câu hỏi. Nếu sai câu nào, hãy đọc lại phần được ghi sau câu đó.

::: check chk:mwy-ready
1. Sao A mờ hơn sao B 5 cấp. Ta nhận được từ nó thông lượng ít hơn bao nhiêu lần? (@eq:tel-magnitude-difference)
2. Một ngôi sao có cấp sao tuyệt đối $M_V = 0$ trông có $V = 10$. Nó ở xa bao nhiêu, nếu không có gì làm mờ ánh sáng của nó? (@eq:dst-distance-modulus)
3. Một vạch có bước sóng khi đứng yên $\qty{656.3}{nm}$ được thấy ở $\qty{656.7}{nm}$. Nguồn đang lại gần hay đi ra xa, và nhanh đến đâu? (@eq:spc-radial-velocity)
4. Một vệ tinh đi quanh Trái Đất trên một đường tròn bán kính $\qty{7000}{km}$. Nó đi nhanh đến đâu? (@eq:circular-speed)
5. Một vệ tinh tự nhiên đi quanh hành tinh của nó với chu kì bằng một phần tư chu kì của một vệ tinh tự nhiên khác. Bán kính của hai quỹ đạo so với nhau thế nào? (@eq:kepler-third-law)
:::

## Dự đoán

Trước khi đọc tiếp, hãy thử đoán. @fig:mwy-predict cho thấy một đĩa sao nhìn từ bên cạnh, với ba vị trí cho Mặt Trời: ở tâm, ở nửa đường ra mép và gần mép. Hãy chọn một vị trí và ghi lại, cùng với một phỏng đoán thứ hai. Từ Trái Đất, mắt chúng ta thấy được bao nhiêu phần của đĩa: toàn bộ, một nửa hay một phần nhỏ? @sec:mwy-globular-clusters trả lời phỏng đoán thứ nhất, và @sec:mwy-dust trả lời phỏng đoán thứ hai.

::: figure fig:mwy-predict {fig=a1-10-predict width=0.8}
Một đĩa sao nhìn từ bên cạnh, mỏng và dẹt, với ba vị trí có thể của Mặt Trời: A ở tâm, B ở nửa đường từ tâm ra mép, C gần mép.
:::
