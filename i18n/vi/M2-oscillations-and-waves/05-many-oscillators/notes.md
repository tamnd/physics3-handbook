---
title: Ghi chú
source: content/M2-oscillations-and-waves/05-many-oscillators/notes.md
source_hash: "ed672bc6"
translator: agent:e1ch02
reviewed_by: ""
---

## Lịch sử

Newton tìm tốc độ âm thanh trong cuốn Principia năm 1687 từ một mô hình coi không khí là một hàng hạt đẩy các hạt bên cạnh. Năm 1759, Joseph-Louis Lagrange, khi đó 23 tuổi, viết các phương trình của một sợi dây mang $N$ hạt bằng nhau. Ông tìm $N$ mode của nó bằng các hàm sin của @sec:chn-sine-modes, và cho $N$ tăng lên để đi đến sợi dây liên tục. Brillouin kể lại lịch sử này trong chương đầu của cuốn sách của ông [@brillouin1946].

Năm 1912, Max Born và Theodore von Kármán dùng chuỗi để tìm nhiệt lượng mà một tinh thể tích trữ. Họ coi tinh thể là một mạng nguyên tử nối với nhau bằng các lò xo, và họ khép mạng lại thành vòng, như vòng của @sec:chn-symmetry, để bề mặt không đóng vai trò gì [@born1912]. Khi đó, tần số cắt của @sec:chn-dispersion đặt ra tần số cao nhất của các dao động của nguyên tử.

## Ứng dụng ngày nay

Sóng của các nguyên tử trong một tinh thể mang nhiệt và âm thanh. Trong lí thuyết lượng tử, mỗi mode của mạng giữ năng lượng theo từng bậc, và các bậc này gọi là phonon. Kittel đưa ra hệ thức tán sắc của một hàng nguyên tử, và của một hàng gồm hai loại nguyên tử, ở cùng dạng như chương này [@kittel2005, Chapter 4]. Khe của @sec:chn-symmetry được đo trong các tinh thể thật bằng tán xạ neutron.

Một mạch bậc thang gồm các cuộn dây và tụ điện là một chuỗi. Mỗi cuộn dây đóng vai trò một vật nặng và mỗi tụ điện đóng vai trò một lò xo, như trong mạch LC của @sec:lac-lc. Mạch bậc thang cho các tín hiệu dưới tần số cắt của nó đi qua và chặn các tín hiệu trên tần số đó, nên nó là một bộ lọc. Sách của Brillouin xét các bộ lọc như vậy cùng với các mạng tinh thể [@brillouin1946].

## Sách khác

French trình bày các chuỗi vật nặng và các sợi dây xâu hạt, với ảnh chụp các mode [@french1971waves, Chapter 5]. Georgi xây dựng các mode của một chuỗi từ tính đối xứng của nó đối với phép dịch dọc theo chuỗi, phương pháp của vòng trong @sec:chn-symmetry [@georgi1993]. Fitzpatrick trình bày đầy đủ chuỗi và giới hạn của nó dẫn tới phương trình sóng [@fitzpatrick2018].

## Thảo luận

- Một chuỗi $N$ vật nặng có $N$ mode, còn một sợi dây có vô số mode. Các mode thêm của sợi dây từ đâu mà có, và một sợi dây thật có tất cả các mode đó không?
- Sợi dây xâu hạt của @ex:chn-ten-nuts theo định luật của sợi dây trơn ở các mode thấp, nhưng không theo ở các mode cao. Một dây đàn guitar được làm từ các nguyên tử. Ở tần số nào thì các nguyên tử của nó sẽ lộ ra?
- Sự chồng phổ nói rằng một sóng ngắn hơn $2a$ giống với một sóng dài hơn. Có thí nghiệm nào trên các vật có thể phân biệt được hai sóng này không?
- Một cú gảy đối xứng không đặt năng lượng vào các mode chẵn. Một cú gảy thật không bao giờ đối xứng hoàn toàn. Một sai lệch nhỏ cỡ nào đã đủ để bạn thấy các mode chẵn?

## Đi tiếp đến đâu

Chương 6 cho khoảng cách $a$ tiến tới không với lực căng và khối lượng trên một đơn vị chiều dài không đổi, và tìm ra phương trình sóng từ @eq:chn-chain (@sec:weq-continuum). Các mode sin trở thành các sóng dừng của một sợi dây trong Chương 8, và tính trực giao của @sec:chn-superposition trở thành quy tắc cho các hệ số Fourier (@sec:stw-fourier-series). Chương 10 trở lại hệ thức tán sắc của chuỗi và tìm tốc độ của năng lượng từ độ dốc của nó (@sec:dsp-chain). Tập M3 Cơ học giải tích tìm các mode chuẩn của mọi hệ ở gần một vị trí cân bằng bền bằng các vectơ riêng của một ma trận đối xứng, định lí của Math 3.0 A1 Đại số tuyến tính. Tập C1 Vật lí chất rắn đưa chuỗi vào ba chiều và vào lí thuyết lượng tử của tinh thể.
