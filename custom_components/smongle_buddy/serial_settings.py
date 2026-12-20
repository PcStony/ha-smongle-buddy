"""Configure an already-open Linux TTY. Never send a query."""
import termios
import tty


def configure(fd):
    try:
        tty.setraw(fd, termios.TCSANOW)
        attrs = termios.tcgetattr(fd)
        forbidden = termios.PARENB | termios.PARODD | termios.CSTOPB | termios.CRTSCTS
        attrs[2] &= ~(termios.CSIZE | forbidden)
        attrs[2] |= termios.CS8 | termios.CREAD | termios.CLOCAL
        attrs[0] &= ~(termios.IXON | termios.IXOFF | termios.IXANY)
        attrs[4] = attrs[5] = termios.B115200
        termios.tcsetattr(fd, termios.TCSANOW, attrs)
        actual = termios.tcgetattr(fd)
    except termios.error as exc:
        raise OSError("TTY configuration failed") from exc
    if (actual[4:6] != [termios.B115200, termios.B115200]
            or actual[2] & (termios.CSIZE | forbidden) != termios.CS8
            or actual[0] & (termios.IXON | termios.IXOFF | termios.IXANY)):
        raise OSError("TTY rejected 115200 8N1")
